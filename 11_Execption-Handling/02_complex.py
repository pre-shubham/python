def tea(serve):
    try:
        print(f"printing {serve} chai ......")
        if serve == "unknown":
            raise ValueError("i think this flavour is not present here...")
    except ValueError as e:
        print("Error :", e)
    else:
        print(f"serving {serve} chai ...")
    finally:
        print("new customer please....")

chai = tea('ginger')
chais = tea('unknown')
