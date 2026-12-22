import os

import subprocess

class S3Sync:

    def sync_artifact_s3(self, folder, aws_bucket_url):
        subprocess.run(["aws", "s3", "sync", folder, aws_bucket_url], check=True)

    def sync_model_s3(self, folder, aws_bucket_url):
        subprocess.run(["aws", "s3", "sync", folder, aws_bucket_url], check=True)