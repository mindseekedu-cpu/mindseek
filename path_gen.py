from collections import deque

class SimplePathGenerator:
    def __init__(self, kg):
        self.kg = kg
    
    def generate_path(self, mastery_scores, threshold=0.8):
        """
        mastery_scores: dict {concept_id: score (0-1)}
        threshold: jika score >= threshold, dianggap sudah mastered
        """
        # Konsep yang belum mastered
        not_mastered = [cid for cid, score in mastery_scores.items() if score < threshold]
        
        # Bangun dependency graph hanya untuk konsep yang belum mastered
        prereq_map = {}
        for cid in not_mastered:
            prereq = self.kg.get_prerequisites(cid)
            # Hanya prerequisite yang juga belum mastered
            prereq_map[cid] = [p for p in prereq if p in not_mastered]
        
        # Topological sort sederhana (Kahn)
        in_degree = {cid: len(prereq_map[cid]) for cid in not_mastered}
        queue = deque([cid for cid in not_mastered if in_degree[cid] == 0])
        result = []
        
        while queue:
            # Prioritaskan yang mastery score-nya paling rendah (paling lemah)
            queue = deque(sorted(queue, key=lambda x: mastery_scores.get(x, 0)))
            cid = queue.popleft()
            result.append(cid)
            # Kurangi in_degree dari konsep yang bergantung padanya
            for other, prereqs in prereq_map.items():
                if cid in prereqs:
                    in_degree[other] -= 1
                    if in_degree[other] == 0:
                        queue.append(other)
        return result

# Contoh penggunaan
if __name__ == '__main__':
    # Kita perlu import KnowledgeGraph dari kg.py
    from kg import KnowledgeGraph
    
    kg = KnowledgeGraph('concepts.json')
    path_gen = SimplePathGenerator(kg)
    
    # Simulasi mastery scores: add_001 sudah dikuasai (0.9), num_001 belum (0.5), add_002 belum (0.2)
    mastery = {
        'num_001': 0.5,
        'num_002': 0.0,  # belum sama sekali
        'add_001': 0.9,  # sudah mastered (di atas threshold 0.8)
        'add_002': 0.2,
        'sub_001': 0.7,
        'sub_002': 0.1
    }
    
    path = path_gen.generate_path(mastery)
    print("Urutan belajar yang direkomendasikan:")
    for i, cid in enumerate(path, 1):
        print(f"{i}. {cid} - {kg.get_name(cid)}")