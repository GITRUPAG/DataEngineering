import numpy as np

sales = [100, 200, 300, 400]
values = [1, 2, 3, 4]

print(sales + values)

sales = np.array([100, 200, 300, np.nan]) # 1D array
values = np.array(values)

print(sales + values)
combined = np.concatenate(sales, values)

updated_sales = sales * 5 # vectorized operations

s = sales - 100

orders = np.array([250, 900, 800, 500, 50])

high_value_orders = orders[(orders > 100) & (orders <= 500)]

print(high_value_orders)

# np.sum(sales)
# np.mean(sales)
# np.max()
# np.min()
# np.median()

print(np.isnan(sales))
print(np.nanmean(sales))

mean_value = np.nanmean(sales)
cleaned = np.where(
    np.isnan(sales),
    mean_value,
    sales
)
print("cleaned")
print(cleaned)



print(updated_sales)

print(type(sales))

print(updated_sales.dtype)

b = updated_sales.astype(float)
print(b)
print(b.dtype)

# updates_sales= []
#
# for amount in sales:
#     updates_sales.append(amount*1.10)
#
# print(updates_sales)

print(np.zeros(5))

print(np.ones(4))

print(np.full(4, 100))

print(np.arange(10))

print(np.arange(1,11,2))

print(np.linspace(0,50,5))

d = np.arange(1, 13)

matrix = d.reshape(3, 4)
print(matrix)

# 100- 0 % 5-1 = 25

data = np.array([
    [100, 200, 300],
    [400, 500, np.nan]
])

print(" column totals", np.sum(data, axis = 0))
print("row totals " , np.sum(data, axis= 1))



print(data)

print(data.ndim)

print(sales.ndim)

print(data.shape)

print(data.size)
print(data.dtype)

print("element : ", data[0][1]) # data[0,1]
print(data[1 , :])

print(sales[0])
print(sales[-1])
print(sales[1:4])
print(sales[:3])
print(sales[2:])





