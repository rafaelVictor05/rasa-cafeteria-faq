from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Tabela de preços do nosso café
PRECOS_CAFE = {
    "expresso": 5.00,
    "capuccino": 8.00,
    "mocha": 10.00
}

class ActionCalcularPedido(Action):
    def name(self) -> Text:
        return "action_calcular_pedido"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # Pega qual café o usuário digitou
        cafe_escolhido = tracker.get_slot("tipo_cafe")

        if not cafe_escolhido:
            dispatcher.utter_message(text="Desculpe, não entendi qual café você quer. Pode repetir?")
            return []

        # Normaliza o texto (deixa minúsculo)
        cafe_lower = cafe_escolhido.lower()

        # Busca o preço no "banco de dados" (nosso dicionário)
        preco = PRECOS_CAFE.get(cafe_lower)

        if preco:
            msg = f"Ótima escolha! Saindo um {cafe_escolhido.capitalize()} quentinho. O valor é de R$ {preco:.2f}."
        else:
            msg = f"Infelizmente não temos {cafe_escolhido} no momento. Temos expresso, capuccino e mocha."

        dispatcher.utter_message(text=msg)

        return []