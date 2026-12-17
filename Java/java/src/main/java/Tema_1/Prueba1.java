package Tema_1;

import java.util.Scanner;

public class Prueba1 {
    public static void main(String[] args) {
        int edad;
        float descuento;
        float producto;
        Scanner escaner = new Scanner(System.in);
        System.out.println("Dime tu edad");
        edad = escaner.nextInt();
        //TODO meter while
        //comentario
        while (edad < 0) {
            System.out.println("Edad incorrecta, intentelo de nuevo");
            System.out.println("Dime tu edad");
            edad = escaner.nextInt();
        }
        if (edad > 60) {
            descuento = 0.3F;
        } else {
            descuento = 0.1F;
        }
        System.out.println("Dime el precio del producto");
        producto = escaner.nextInt();
        float importeDescuento = producto * descuento;
        float precioFinal = producto - importeDescuento;
        System.out.println(precioFinal);
        System.out.println("Descuento aplicado al producto: " + importeDescuento);
        System.out.println("Precio final del producto: " + precioFinal);
    }

}