import boto3
import json

def main():
    # Create an S3 client
    s3 = boto3.client('s3')

    # List all buckets
    response = s3.list_buckets()

    print("S3 Buckets:")
    print("response:", response)  # Debugging line to print the full response
    
    #for bucket in response['Buckets']:
        #print(f"- {bucket['Name']}")

if __name__ == "__main__":
    main()