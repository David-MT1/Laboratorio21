import json

equipos = [
    {
        "Nombre": "Barcelona",
        "País": "España",
        "nivelAtaque": 90,
        "nivelDefensa": 85
    },
    {
        "Nombre": "Bayern Múnich",
        "País": "Alemania",
        "nivelAtaque": 92,
        "nivelDefensa": 88
    },
    {
        "Nombre": "Manchester City",
        "País": "Inglaterra",
        "nivelAtaque": 95,
        "nivelDefensa": 90
    },
    {
        "Nombre": "Boca Juniors",
        "País": "Argentina",
        "nivelAtaque": 85,
        "nivelDefensa": 83
    }
]

json_equipos = json.dumps(equipos, indent=4, ensure_ascii=False)

print(json_equipos)

