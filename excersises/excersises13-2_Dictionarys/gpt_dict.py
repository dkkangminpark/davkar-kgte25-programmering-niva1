myDic = {
    "generator": {"antal": 8, "kategori": "elförsörjning", "plats": "kommunhuset"},
    "förstahjälpenkit": {"antal": 25, "kategori": "sjukvård", "plats": "brandstation"},
    "vattendunkar": {"antal": 120, "kategori": "vatten", "plats": "lager1"},
    "filtar": {"antal": 80, "kategori": "utrustning", "plats": "lager2"},
}

print(myDic)
print(f"Antal Generatorer: {myDic["generator"]["antal"]}")
print(f"Plats Första Hjälpen: {myDic["förstahjälpenkit"]["plats"]}")
myDic["anes"] = {"antal": 99, "kategori": "människa", "plats": "morgonvägen10"}
print(myDic["anes"])


