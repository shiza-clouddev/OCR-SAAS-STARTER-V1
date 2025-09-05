import json
from typing import List, Dict, Optional
from datetime import datetime

import boto3
from botocore.config import Config as BotoConfig
from botocore.exceptions import ClientError

class S3Storage:
    def __init__(self, bucket: str, endpoint_url: str, region_name: str = "us-east-1"):
        self.bucket = bucket
        self.s3 = boto3.client(
            "s3",
            endpoint_url=endpoint_url,
            region_name=region_name,
            config=BotoConfig(s3={"addressing_style": "path"}),
        )
        self._ensure_bucket()

    def _ensure_bucket(self):
        try:
            self.s3.head_bucket(Bucket=self.bucket)
        except ClientError:
            # Create if doesn't exist
            try:
                self.s3.create_bucket(Bucket=self.bucket)
            except ClientError as e:
                # Bucket might already exist in a race; ignore if so
                code = e.response.get("Error", {}).get("Code")
                if code not in ("BucketAlreadyOwnedByYou", "BucketAlreadyExists"):
                    raise

    def upload_bytes(self, key: str, data: bytes, content_type: str = "application/octet-stream"):
        self.s3.put_object(Bucket=self.bucket, Key=key, Body=data, ContentType=content_type)

    def upload_text(self, key: str, text: str, content_type: str = "text/plain; charset=utf-8"):
        self.s3.put_object(Bucket=self.bucket, Key=key, Body=text.encode("utf-8"), ContentType=content_type)

    def presign(self, key: str, expires_in: int = 3600) -> str:
        return self.s3.generate_presigned_url(
            "get_object", Params={"Bucket": self.bucket, "Key": key}, ExpiresIn=expires_in
        )

    def list_items(self, limit: int = 50) -> List[Dict]:
        # We store one meta.json per item under items/<id>/meta.json
        # List all meta.json and return sorted by created_at desc
        paginator = self.s3.get_paginator("list_objects_v2")
        pages = paginator.paginate(Bucket=self.bucket, Prefix="items/")
        metas: List[Dict] = []
        for page in pages:
            for obj in page.get("Contents", []):
                key = obj["Key"]
                if key.endswith("meta.json"):
                    try:
                        meta_obj = self.s3.get_object(Bucket=self.bucket, Key=key)
                        data = meta_obj["Body"].read().decode("utf-8")
                        meta = json.loads(data)
                        metas.append(meta)
                    except Exception:
                        # Skip unreadable
                        continue
        metas.sort(key=lambda m: m.get("created_at", ""), reverse=True)
        return metas[:limit]

    def get_item_meta(self, item_id: str) -> Optional[Dict]:
        key = f"items/{item_id}/meta.json"
        try:
            obj = self.s3.get_object(Bucket=self.bucket, Key=key)
            data = obj["Body"].read().decode("utf-8")
            return json.loads(data)
        except Exception:
            return None
