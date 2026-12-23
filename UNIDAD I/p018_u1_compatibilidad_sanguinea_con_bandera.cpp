// Programa: Compatibilidad Sanguinea (version con bandera bool y string)
// Funcion : Solicita el tipo de sangre del donante y receptor (8 tipos), determina si la donacion es compatible con switch anidados y una bandera bool, y muestra el resultado unificado al final usando string.
#include <iostream>
#include <string>
using namespace std;

int main() {
    int num_opcion_donante, num_opcion_receptor;
    string cad_donante, cad_receptor;
    bool es_compatible = false;

    cout << "=== Consulta de Compatibilidad Sanguinea ===\n\n";
    cout << "Tipos de sangre disponibles:\n";
    cout << "1. O-\n2. O+\n3. A-\n4. A+\n5. B-\n6. B+\n7. AB-\n8. AB+\n\n";

    cout << "Seleccione el tipo de sangre del DONANTE: ";
    cin >> num_opcion_donante;
    cout << "Seleccione el tipo de sangre del RECEPTOR: ";
    cin >> num_opcion_receptor;

    switch (num_opcion_donante) {
        case 1: cad_donante = "O-"; es_compatible = true; break;
        case 2:
            cad_donante = "O+";
            switch (num_opcion_receptor) {
                case 2: case 4: case 6: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 3:
            cad_donante = "A-";
            switch (num_opcion_receptor) {
                case 3: case 4: case 7: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 4:
            cad_donante = "A+";
            switch (num_opcion_receptor) {
                case 4: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 5:
            cad_donante = "B-";
            switch (num_opcion_receptor) {
                case 5: case 6: case 7: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 6:
            cad_donante = "B+";
            switch (num_opcion_receptor) {
                case 6: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 7:
            cad_donante = "AB-";
            switch (num_opcion_receptor) {
                case 7: case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        case 8:
            cad_donante = "AB+";
            switch (num_opcion_receptor) {
                case 8: es_compatible = true; break;
                default: es_compatible = false;
            }
            break;
        default: cout << "\nOpcion de donante invalida.\n"; return 1;
    }

    switch (num_opcion_receptor) {
        case 1: cad_receptor = "O-"; break;
        case 2: cad_receptor = "O+"; break;
        case 3: cad_receptor = "A-"; break;
        case 4: cad_receptor = "A+"; break;
        case 5: cad_receptor = "B-"; break;
        case 6: cad_receptor = "B+"; break;
        case 7: cad_receptor = "AB-"; break;
        case 8: cad_receptor = "AB+"; break;
        default: cout << "\nOpcion de receptor invalida.\n"; return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Donante: " << cad_donante << "\n";
    cout << "Receptor: " << cad_receptor << "\n";

    if (es_compatible)
        cout << "Compatibilidad: SI, la donacion es compatible.\n";
    else
        cout << "Compatibilidad: NO, la donacion NO es compatible.\n";

    return 0;
}
