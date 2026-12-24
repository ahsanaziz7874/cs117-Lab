def ask_positive(message, number_type=float):
    """Keep asking until the user enters a number above zero."""
    while True:
        try:
            value = number_type(input(message))
            if 0 < value < float("inf"):
                return value
            print("Value must be greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


count = ask_positive("Number of files: ", int)

total_mb = 0
for i in range(1, count + 1):
    total_mb += ask_positive(f"Size of file {i} in MB: ")

storage_gb = ask_positive("Available storage in GB: ")
speed_mbps = ask_positive("Speed in Mbps: ")
copies = ask_positive("Number of backup copies: ", int)

total_mb *= copies
storage_mb = storage_gb * 1024
seconds = (total_mb * 8) / speed_mbps

print(f"\nTotal size: {total_mb:.2f} MB")
print(f"Estimated time: {seconds:.2f} seconds ({seconds / 60:.2f} minutes)")

if total_mb > storage_mb:
    print("The backup does NOT fit.")
else:
    print("The backup fits.")
    print(f"Space left: {storage_mb - total_mb:.2f} MB")
