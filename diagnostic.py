import json

class SimpleDiagnostic:
    def __init__(self, questions_path):
        with open(questions_path, 'r') as f:
            self.questions = json.load(f)
        # Kelompokkan soal berdasarkan concept_id
        self.questions_by_concept = {}
        for q in self.questions:
            cid = q['concept_id']
            if cid not in self.questions_by_concept:
                self.questions_by_concept[cid] = []
            self.questions_by_concept[cid].append(q)
    
    def test_concept(self, concept_id, user_answers):
        """
        user_answers: list of (question_id, chosen_option_index)
        Returns mastery score (0-1)
        """
        questions_for_concept = self.questions_by_concept.get(concept_id, [])
        if not questions_for_concept:
            return 0.0
        
        correct_count = 0
        total = 0
        for q in questions_for_concept:
            # Cari jawaban user untuk soal ini
            user_choice = None
            for qid, ans in user_answers:
                if qid == q['id']:
                    user_choice = ans
                    break
            if user_choice is not None:
                total += 1
                if user_choice == q['correct']:
                    correct_count += 1
        if total == 0:
            return 0.0
        return correct_count / total

# Contoh simulasi: tes konsep add_001 dengan jawaban user
if __name__ == '__main__':
    diag = SimpleDiagnostic('questions.json')
    
    # Simulasi: user menjawab 2 soal untuk add_001, jawaban benar semua
    jawaban_user = [
        ('q_add_001_1', 1),  # benar (7)
        ('q_add_001_2', 2)   # benar (7)
    ]
    score = diag.test_concept('add_001', jawaban_user)
    print(f"Mastery score untuk add_001: {score}")
    
    # Simulasi jawaban salah satu
    jawaban_salah = [
        ('q_add_001_1', 0),  # salah (jawab 6)
        ('q_add_001_2', 2)   # benar
    ]
    score2 = diag.test_concept('add_001', jawaban_salah)
    print(f"Mastery score dengan satu salah: {score2}")