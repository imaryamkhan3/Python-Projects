products={
"rice":50,"potato":60,"cake":100,"lemon":20
}
print("\t GROCERY DETAILS ")
print("Rice ",products["rice"])
print("\nPotato",products["potato"])
print("\nCake",products["cake"])
print("\nLemon",products["lemon"])

print("Total items ",len(products))
print("Total price ",sum(products.values()))