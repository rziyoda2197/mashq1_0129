cars = [
    {"model": "Nexia", "available": True},
    {"model": "Cobalt", "available": True}
]

def rent_car(model):
    for c in cars:
        if c["model"] == model and c["available"]:
            c["available"] = False
            print("🚗 Ijaraga berildi")
            return
    print("❌ Mashina topilmadi")

def return_car(model):
    for c in cars:
        if c["model"] == model:
            c["available"] = True
            print("✅ Qaytarildi")

rent_car("Nexia")
return_car("Nexia")
