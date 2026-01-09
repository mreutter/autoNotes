import os

#for key, value in os.environ.items():
#    print(f'{key}: {value}')

name = os.getenv("MY_NAME", "World")
print(f"Hello {name} from python")