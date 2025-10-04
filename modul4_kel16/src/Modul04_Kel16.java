public class Modul04_Kel16 {
           static  void cetakKelompok(String kelompok) {
                System.out.println(kelompok);
            }

            static void cetakHello() {
                System.out.println("Halo Praktikan Pemrograman Dasar 2025 ^^");
            }

            static String returnParam(String text) {
                return text;
            }

            static String returnText() {
                return "Hari ini kita akan belajar mengenai Function dan Method";
            }
            public static void main(String[] args) {

                cetakKelompok("Kelompok 16");

                cetakHello();

                System.out.println(returnParam ("Ini merupakan function return type"));



                System.out.println(returnText());
            }
        }
