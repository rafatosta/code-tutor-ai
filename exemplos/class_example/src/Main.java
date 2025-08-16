//TIP To <b>Run</b> code, press <shortcut actionId="Run"/> or
// click the <icon src="AllIcons.Actions.Execute"/> icon in the gutter.
public class Main {
    public static void main(String[] args) {

        Carro novo_carro = new Carro("VW", "jps1213");

        novo_carro.placa = "poi456789"

        System.out.println(novo_carro.getMarca());
        System.out.println(novo_carro.getPlaca());

    }
}