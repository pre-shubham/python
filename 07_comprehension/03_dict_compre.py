tea_price_inr = {
    "Masala chai": 40,
    "Green Tea": 50,
    "Lemon Tea": 200
}

# tea:price is key:value pair

tea_price_usd = {tea:price/80 for tea, price in tea_price_inr.items()}
print(tea_price_usd)