import pandas as pd
import boto3
from io import StringIO
import os
from datetime import datetime

REGION_NAME = 'us-west-2'

class ExcelS3Processor:
    def __init__(self, aws_access_key=None, aws_secret_key=None, region=REGION_NAME) :
        """
        Initialize the processor with AWS credentials
        If credentials are None, boto3 will use the environment variables or IAM roles.
        """
        if aws_access_key and aws_secret_key:
            self.s3_client = boto3.client(
                's3',
                aws_access_key_id=aws_access_key,
                aws_secret_access_key=aws_secret_key,
                region_name=region
            )
        else:
            self.s3_client = boto3.client('s3', region_name=region)

    def read_excel(self,file_path) :
        """Read Excel file and return DataFrame"""
        try :
            df = pd.read_excel(file_path)
            print(f"Successfully read {len(df)} rows from {file_path}")
            return df
        except Exception as e :
            print(f"Error readig Excel file: {e}")
            return None
        
    def process_rows(self, df) :
        """
        Process the DataFrame rows
        Example : Filter rows, add timestamp, etc.
        Modify this method based on your processing needs
        """
        if df is None or df.empty :
            print("No data to process")
            return None
        
        # Example processing : add a timestamp column
        df['Process Time'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        #Example: Filter out rows with null values in first column
        df_processed = df.dropna(subset=[df.columns[2]])

        print(f"Processed {len(df_processed)} rows")
        return df_processed

    def upload_to_s3(self, df, bucket_name, file_name):
        """Upload processed DataFrame to S3 as CSV"""
        if df is None or df.empty :
            print("No data to upload")
            return False
        
        try :
            # Convert DataFrame to CSV string
            csv_buffer = StringIO()
            df.to_csv(csv_buffer, index=False)

            self.s3_client.put_object(
                Bucket = bucket_name,
                Key=file_name,
                Body=csv_buffer.getvalue()
            )

            print(f"Successfully uploaded to s3://{bucket_name}/{file_name}")
            return True
        
        except Exception as e :
            print(f"Error uploading to S3: {e}")
            return False
        
    def process_and_upload(self, excel_path, bucket_name, output_filename=None):
        """Main method to read, process, and upload Excel data"""

        df = self.read_excel(excel_path)
        if df is None :
            return False
        
        #Process rows
        df_processed = self.process_rows(df)
        if df_processed is None :
            return False
        
        #Generate output filename if not provided
        if output_filename is None :
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_filename = f"processed_data_{timestamp}.csv"

        # Upload to S3
        return self.upload_to_s3(df_processed, bucket_name, output_filename)


    
    

