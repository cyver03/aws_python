import ExcelProcessor

if __name__ == '__main__':
    # Initialize processor
    # Option 1: Use environment variables or IAM role
    processor = ExcelProcessor.ExcelS3Processor()

    # Option 2: Provide credentials explicitly (not recommended for production)
    # processor = ExcelS3Processor(
    #     aws_access_key='YOUR_ACCESS_KEY',
    #     aws_secret_key='YOUR_SECRET_KEY',
    #     region='us-east-1'
    # )

    #Process and upload
    excel_file = 'data.xlsx'
    s3_bucket = 'read-excel-testing'
    
    processor.process_and_upload(excel_file, s3_bucket)