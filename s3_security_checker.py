import random

# Sample S3 bucket names (simulation)
buckets = [
    "backup-data",
    "user-images",
    "app-storage",
    "logs-storage"
]

# Function to scan buckets
def scan_buckets():

    print("\n🔍 Starting Cloud Security Scan...\n")

    for bucket in buckets:

        print(f"Checking Bucket: {bucket}")

        # Simulated security checks
        is_public = random.choice([True, False])
        encrypted = random.choice([True, False])

        # Public access check
        if is_public:
            print(f"[CRITICAL] Public Bucket → {bucket}")
        else:
            print(f"[SAFE] Private Bucket → {bucket}")

        # Encryption check
        if not encrypted:
            print(f"[WARNING] No Encryption → {bucket}")

        print()

    print("✅ Scan Completed Successfully\n")

# Main program
if __name__ == "__main__":
    print("PROGRAM STARTED")
    scan_buckets()