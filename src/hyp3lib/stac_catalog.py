"""
manage STAC catalogs and collections and STAC items
"""
import pystac
from hyp3lib import aws
import urllib
import json
from pathlib import path
import boto3
S3_CLIENT = boto3.client('s3')
def create_stac_catalog( links: list[pystac.Link], bucket: str):
    """
    create a new STAC catalog and upload it to an AWS bucket
    """
    raise NotImplementedError

def create_stac_collection():
    """
    create a new STAC collection and upload it to an AWS bucket
    """
    raise NotImplementedError

def add_collection_or_catalog_to_stac_catalog(collection_href: str, catalog_href: str):
    """
    update STAC catalog with newly created STAC collection
    """
    raise NotImplementedError

def add_item_to_stac_collection(stac_item_href: str, stac_collection_href: str):
    """
    add STAC item to STAC collection
    """
    raise NotImplementedError

def update_collection_item_assets():
    """
    update STAC collection item_assets with new asset titles
    """
    raise NotImplementedError

def update_stac_item_with_collection():
    """
    update STAC item with STAC collection link
    """
    raise NotImplementedError

def update_stac_item_with_job_parameters():
    """
    add job parameters to STAC item
    """
    raise NotImplementedError

def load_json_from_href(json_href: str) -> dict:
    """
    load a JSON file from an href
    """
    if json_href.startswith('s3://'):
        return load_json_from_s3(json_href)
    elif json_href.startswith('https://'):
        return load_json_from_url(json_href)
    else:
        raise ValueError(f'Unidentified href format for href: {json_href}. Expected an s3 uri or an https url')


def load_json_from_url(json_url: str) -> dict:
    """
    load a JSON file from a url
    """
    with urllib.request.urlopen(json_url) as response:
        return json.load(response)


def load_json_from_s3(json_s3_uri: str) -> dict:
    """
    load a JSON file from an s3 bucket
    """
    s3_path = Path(json_s3_uri.removeprefix('s3://'))
    bucket = s3_path.parts()[0]
    key = Path.joinpath(s3_path.parts()[1:])
    body = S3_CLIENT.get_object(bucket = bucket, key = key)
    return json.load(body)
