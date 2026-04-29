import json

class KnowledgeGraph:
    def __init__(self, json_path):
        with open(json_path, 'r') as f:
            self.data = json.load(f)
        # Buat kamus agar mudah mencari konsep berdasarkan id
        self.concepts = {}
        for c in self.data['concepts']:
            self.concepts[c['id']] = c
    
    def get_prerequisites(self, concept_id):
        """Mengembalikan daftar id konsep yang harus dikuasai sebelum konsep ini"""
        if concept_id not in self.concepts:
            return []
        return self.concepts[concept_id].get('prerequisites', [])
    
    def get_name(self, concept_id):
        return self.concepts.get(concept_id, {}).get('name', 'Tidak diketahui')

# Test jika file ini dijalankan langsung
if __name__ == '__main__':
    kg = KnowledgeGraph('concepts.json')
    print("Prerequisite dari num_002:", kg.get_prerequisites('num_002'))
    print("Nama num_001:", kg.get_name('num_001'))