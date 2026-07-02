public class Test {
    public static void main(String[] args) {
        System.out.println("Bonjour depuis Java !");
        
        // Variables
        String nom = "Evrard";
        int age = 24;
        System.out.println("Je m'appelle " + nom + " et j'ai " + age + " ans");
        
        // Tableau
        String[] matieres = {"Maths", "Physique", "Informatique"};
        System.out.println("Première matière : " + matieres[0]);
        
        // Boucle
        for (int i = 1; i <= 5; i++) {
            System.out.println("Compteur : " + i);
        }
        
        // Condition
        int note = 15;
        if (note >= 10) {
            System.out.println("✅ Admis");
        } else {
            System.out.println("❌ Non admis");
        }
        
        // Appel d'une fonction
        direBonjour("Alice");
    }
    
    public static void direBonjour(String prenom) {
        System.out.println("Bonjour " + prenom + " !");
    }
}