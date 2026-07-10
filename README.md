# Proiect Vedere Artificiala 2 – Detectarea si recunoadterea faciala a personajelor din serialul de desene animate Scooby-Doo

**Versiune Python utilizată:** 3.12.10

---

## 1. Librării utilizate

numpy==2.1.2
opencv-python==4.12.0.88
matplotlib==3.9.2
scikit-image==0.26.0
scikit-learn==1.8.0

## 2. Cum sa rulezi

### Task 1 -  Detectarea faciala

Proiectul se ruleaza din fisierul "RunProject.py".

Modelul si descriptorii sunt salvati in folderul "salveazaFisiere", care trebuie sa fie in acelasi director cu codul sursa. Daca acestea nu exista, ele vor fi generate automat. Procesul de extragere si antrenare dureaza aproximativ 1 minut.

Imaginile de test sunt preluate din folderul specificat prin parametrul "dir_test_examples" din clasa Parameters (fisierul "Parameters.py"). Tipul fisierelor procesate (ex: jpg) este setat la inceputul functiei run din fisierul "FacialDetector.py".

Daca sunt disponibile anotatii pentru imaginile de test si se doreste evaluarea rezultatelor, se poate seta parametrul "path_annotations" din Parameters.py.

Rezultatele detectiei sunt salvate in folderul "463_Colt_Sebastian", sub forma de fisiere .npy. Locatia de salvare poate fi schimbata prin modificarea parametrului "dir_solutie_task1" din Parameters.py.

Pentru afisarea rezultatelor (cu ground truth, daca exista), se poate decomenta ultimul if din RunProject.py si se va seta corespunzator variabila params.has_annotations.

Observatii

Fisierul "getDimensiuneWindow.py" nu este necesar pentru rularea proiectului. Acesta a fost folosit doar pentru analiza anotatiilor de antrenare si vizualizare.

### Task 2 & Bonusi

Nu a fost implementat nimic pentru task-ul 2 (recunoastere faciala) si bonusuri.
