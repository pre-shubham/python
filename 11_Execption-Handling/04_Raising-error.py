def brew_chai(flavour):
    if flavour not in ["ginger","chai","apple"]:
        raise ValueError("unsupported chai....")
    print(f"chai please {flavour}")


chai = brew_chai("apple")
chai = brew_chai("apples")
