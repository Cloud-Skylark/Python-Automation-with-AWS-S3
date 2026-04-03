from backup import create_backup
from s3_handler import upload_to_s3, create_bucket, list_buckets
from utils import spinner
import os

def main():

    print("\n=== CloudVault Backup Automation ===\n")

    source = input("Enter folder path to backup: ")

    base_dir = os.path.dirname(os.path.abspath(__file__))
    destination = os.path.join(base_dir, "Backup_Data")

    print(f"\nBackup destination set to: {destination}")

    spinner("Creating compressed backup...")
    backup_file = create_backup(source, destination)

    print(f"\nBackup created: {backup_file}")

    choice = input("\nDo you want to upload backup to AWS S3? (y/n): ")

    if choice.lower() != "y":
        print("\nBackup stored locally only ✅")
        return   

    print("\nChecking AWS buckets...\n")

    buckets = list_buckets()

    if buckets:
        print("Existing Buckets:")
        for b in buckets:
            print(f" - {b}")

        choice = input("\nUse existing bucket? (y/n): ")

        if choice.lower() == "y":
            bucket_name = input("Enter bucket name: ")

            if bucket_name not in buckets:
                print("\nBucket not found!")
                create = input("Create this bucket? (y/n): ")

                if create.lower() == "y":
                    create_bucket(bucket_name)
                else:
                    print("Upload cancelled")
                    return   

        else:
            bucket_name = input("Enter new bucket name: ")
            create_bucket(bucket_name)

    else:
        bucket_name = input("No buckets found. Enter new bucket name: ")
        create_bucket(bucket_name)

    upload_to_s3(backup_file, bucket_name)


if __name__ == "__main__":
    main()