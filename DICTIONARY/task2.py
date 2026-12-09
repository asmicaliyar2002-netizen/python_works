mobiles = {"Apple":{"model":"iphone 13","price":130000,"color":"black"},
           "Samsung":{"model":"Galaxy S21","price":95000,"color":"white"},
           "Google":{"model":"Pixel 6","price":40000,"color":"black"}  
        }


# wap to print the model and price of each mobile in the dictionary
# result = {}
# for i in mobiles:
#     values = mobiles.get(i)
#     model = values.get("model")
#     price = values.get("price")
#     result[i] = [model,price]
# print(result)

# wap to get the mobiles model name which have price between 50k and 1 lakh
# result = {}
# for i in mobiles:
#     values = mobiles.get(i)
#     model = values.get("model")
#     price = values.get("price")
#     if price > 50000 and price < 100000:
#         result[i] = [model,price]
# print(result)

# wap to get the mobiles which have the price above 90k and color is black
result = {}
for i in mobiles:
    values = mobiles.get(i)
    price = values.get("price")
    model = values.get("model")
    color = values.get("color")
    if price > 90000 and color =="black":
        result[i] = [model,price,color]
print(result)