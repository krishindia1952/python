#pip install psutil
import psutil

# Get virtual memory details
mem = psutil.virtual_memory()

print(f"Total RAM     : {mem.total / (1024 ** 3):.2f} GB")
print(f"Available RAM : {mem.available / (1024 ** 3):.2f} GB")
print(f"Used RAM      : {mem.used / (1024 ** 3):.2f} GB")
print(f"RAM Usage     : {mem.percent}%")



swap = psutil.swap_memory()
print(f"Swap Total : {swap.total / (1024 ** 3):.2f} GB")
print(f"Swap Used  : {swap.used / (1024 ** 3):.2f} GB")