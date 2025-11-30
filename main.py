import logging
import sys

from requests import HTTPError
from tqdm import tqdm
from cat import Cat
from ya_disk import YaDisk


if __name__ == '__main__':
    logging.basicConfig(stream=sys.stderr, level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    type_of_cat:str = input()
    pict_text: str = input()
    ya_disk_access_token: str = input()
    ya_disk: YaDisk = YaDisk(access_token=ya_disk_access_token)
    cat: Cat = Cat(type_of_cat)

    logging.info('check if the directory exists on Yandex Disk')
    get_dir_info_resp = ya_disk.get_dir_on_disk_info('PD-136')
    dir_to_upload: str = ''

    if get_dir_info_resp.status_code == 200:
        logging.info('if the directory exists on Yandex Disk, delete it and re-create it')
        ya_disk.delete_dir('PD-136')
        dir_to_upload = ya_disk.create_dir('PD-136')
    elif get_dir_info_resp.status_code == 404:
        logging.info('if the directory doesn\'t exist on Yandex Disk, create it')
        dir_to_upload = ya_disk.create_dir('PD-136')
    else:
        raise HTTPError(get_dir_info_resp.status_code)

    url_to_download_cat: str = cat.prepare_cat_download_url(pict_text)
    for i in tqdm(range(10), desc=f'Downloading cats from {url_to_download_cat} and uploading them to Yandex Disk'):
        ya_disk.upload_file_from_ext_resource(f'{dir_to_upload}/{pict_text}.jpg', url_to_download_cat)

    logging.info('create result.json')
    path_to_json_on_local_disk = 'result.json'
    ya_disk.create_json_file(path_to_json_on_local_disk, dir_to_upload)

    logging.info('upload result.json to Yandex Disk')
    link_to_upload_json = ya_disk.get_upload_link(f'{dir_to_upload}/result.json')
    ya_disk.upload_file(link_to_upload_json, 'result.json')