import pandas as pd

# data = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9],
# ]

# df = pd.DataFrame(data)
# print(df)



df = pd.DataFrame([
    [1,2,3],
    [4,5,6],
    [7,8,9],
], index=['senin','selasa','rabu'], 
columns=['barang a','barang b','barang c'])
df['barang d'] = [11,25,50]

df['total'] = df.sum(axis=1)

df.loc['total'] = df.sum(axis=0)

print(df)


index_nilai_tertinggi_perkolom = df.idxmax(axis=0)
print(index_nilai_tertinggi_perkolom)









# df.to_csv('data_penjualan.csv', sep=';')