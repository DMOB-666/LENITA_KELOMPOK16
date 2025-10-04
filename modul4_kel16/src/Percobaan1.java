public class Percobaan1 {
    public static void main(String[] args) {
        // panggil method static dari Modul04_Kel16
        Modul04_Kel16.cetakKelompok("Kelompok XX");
        Modul04_Kel16.cetakHello();
        System.out.println(Modul04_Kel16.returnParam("Ini merupakan function return type"));
        System.out.println(Modul04_Kel16.returnText());

        // buat objek dari ContohClass
        ContohClass objek = new ContohClass();
        objek.menyapa();
        System.out.println(objek.perkenalan("Budi", "Semarang", "Mendaki Gunung"));
        objek.printUmur(17);
    }
}
