from kg import KnowledgeGraph
from diagnostic import SimpleDiagnostic
from path_gen import SimplePathGenerator

def main():
    print("=== MINDSEEK DEMO ===\n")
    
    # Load knowledge graph
    kg = KnowledgeGraph('concepts.json')
    diag = SimpleDiagnostic('questions.json')
    path_gen = SimplePathGenerator(kg)
    
    # Simulasi data siswa (misalnya hasil dari diagnostic)
    # Di real app, ini akan diisi dari jawaban user
    print("Simulasi: Siswa A (Kelas K2)")
    print("Berdasarkan jawaban soal, diperoleh mastery score:\n")
    
    # Contoh mastery (bisa diganti-ganti)
    mastery = {
        'num_001': 0.2,   # sudah bisa
        'num_002': 0.4,   # lemah
        'add_001': 0.8,   # pas di threshold (belum dianggap mastered kalau strict <0.8)
        'add_002': 0.2,   # sangat lemah
        'sub_001': 0.7,   # cukup
        'sub_002': 0.0    # belum sama sekali
    }
    
    for cid, score in mastery.items():
        print(f"  {kg.get_name(cid)}: {score*100:.0f}%")
    
    print("\n=== Learning Path ===")
    path = path_gen.generate_path(mastery, threshold=0.8)
    if not path:
        print("Semua konsep sudah dikuasai! Selamat.")
    else:
        for i, cid in enumerate(path, 1):
            print(f"{i}. {kg.get_name(cid)}")
        estimasi_menit = len(path) * 5
        print(f"\nEstimasi waktu belajar: {estimasi_menit} menit")
    
    print("\n=== Rekomendasi untuk Orang Tua ===")
    # Konsep terlemah (nilai terendah)
    weakest = min(mastery.items(), key=lambda x: x[1])
    print(f"Anak Anda paling perlu dibantu di: {kg.get_name(weakest[0])}")
    print("Saran: Minta anak menjelaskan konsep ini dengan kata-katanya sendiri.")
    
if __name__ == '__main__':
    main()