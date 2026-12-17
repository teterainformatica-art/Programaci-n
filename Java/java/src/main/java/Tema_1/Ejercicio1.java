package Tema_1;

import java.util.Scanner;

public class Ejercicio1 {
    public static void main(String[] args) {
        float notaMax = 0;
        Scanner escaner = new Scanner(System.in);
        System.out.println("Dime la letra del Grupo (A/B/C/D)");
        String grupo = escaner.next();
        int nAlumno =0;
        String nombreMax = "";

        if (grupo.equals("A")) {
            nAlumno = 25;
        }
        if (grupo.equals("B")) {
            nAlumno = 28;
        }
        if (grupo.equals("C")) {
            nAlumno = 31;
        }
        if (grupo.equals("D")) {
            nAlumno = 29;
        }
        for (int contador = 0; contador < nAlumno ; contador++) {
            System.out.println("Dime el nombre del alumno");
            String alumno = escaner.nextLine();
            System.out.println("Dime la nota del primer trimestre");
            float nota1 = escaner.nextInt();
            escaner.nextLine();
            System.out.println("Dime la nota del segundo trimestre");
            float nota2 = escaner.nextInt();
            escaner.nextLine();
            System.out.println("Dime la nota del tercer trimestre");
            float nota3 = escaner.nextInt();
            escaner.nextLine();
            float media = (nota1 + nota2 + nota3) / 3;
            if (media > notaMax) {
                notaMax = media;
                nombreMax = alumno;
            }

        }
        System.out.println("El alumno" +nombreMax +"tiene la maxima nota con" +notaMax);

    }
}
//TODO el print y el calculo de mas alumnos