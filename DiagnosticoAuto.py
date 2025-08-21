#Sergio Andres Narvaez Cachaya


class Regla:
    def __init__(self, condiciones, conclusion):
        self.condiciones = condiciones
        self.conclusion = conclusion


class SistemaExpertoAuto:
    def __init__(self):
        # Base de conocimiento: reglas iniciales
        self.reglas = [
            Regla(["no_arranca", "luces_apagadas"], "Posible causa: batería descargada"),
            Regla(["no_arranca", "luces_encendidas"], "Posible causa: fallo en el motor de arranque"),
            Regla(["arranca", "se_apaga_acelerar"], "Posible causa: problema en el suministro de combustible"),
            Regla(["humo_negro"], "Posible causa: mezcla rica de combustible"),
            Regla(["humo_blanco_constante"], "Posible causa: falla en la junta de culata")
        ]

    def diagnosticar(self, sintomas):
        """
        Recibe una lista de síntomas (hechos) y revisa qué regla se cumple.
        """
        for regla in self.reglas:
            if all(cond in sintomas for cond in regla.condiciones):
                return regla.conclusion
        return "No se encontró un diagnóstico con los síntomas dados."


# ===============================
# Programa principal
# ===============================
if __name__ == "__main__":
    sistema = SistemaExpertoAuto()
    sintomas = []

    print("=== SISTEMA EXPERTO: DIAGNÓSTICO DE AUTOS 🚗🔧 ===\n")
    print("Responde con 's' para Sí o 'n' para No.\n")

    # Preguntas al usuario
    if input("¿El auto arranca? (s/n): ").lower() == "n":
        sintomas.append("no_arranca")
        if input("¿Las luces del tablero encienden? (s/n): ").lower() == "s":
            sintomas.append("luces_encendidas")
        else:
            sintomas.append("luces_apagadas")
    else:
        sintomas.append("arranca")
        if input("¿El auto se apaga al acelerar? (s/n): ").lower() == "s":
            sintomas.append("se_apaga_acelerar")

    if input("¿Sale humo negro del escape? (s/n): ").lower() == "s":
        sintomas.append("humo_negro")

    if input("¿Sale humo blanco constante del escape? (s/n): ").lower() == "s":
        sintomas.append("humo_blanco_constante")

    # Diagnóstico
    print("\n=== RESULTADO DEL DIAGNÓSTICO ===")
    print(sistema.diagnosticar(sintomas))


#Sergio Andres Narvaez Cachaya