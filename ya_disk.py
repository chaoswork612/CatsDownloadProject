import json
import requests
from requests import Response, HTTPError


class YaDisk:
    def __init__(self, access_token: str) -> None:
        self.headers: dict = {'Authorization': 'OAuth ' + access_token,
                        'Accept': 'application/json',
                        'Content-Type': 'application/json'}
        self.base_url: str = 'https://cloud-api.yandex.net'

    def create_dir(self, path: str) -> str:
        url = f'{self.base_url}/v1/disk/resources'
        params: dict = {'path': path}
        resp: Response = requests.put(url, params=params, headers=self.headers)
        if resp.status_code == 201:
            return resp.json()['href'].split('%2F')[-1]
        else: raise HTTPError(resp.status_code)

    def get_upload_link(self, path: str) -> str:
        params: dict = {'path': path, 'overwrite': True}
        resp: Response = requests.get(f'{self.base_url}/v1/disk/resources/upload', headers=self.headers, params=params)
        return resp.json()['href']

    def upload_file(self, upload_link: str, file_path: str) -> Response:
        files = {'file': open(file_path, 'rb')}
        resp: Response = requests.put(upload_link, files=files)
        resp.raise_for_status()
        return resp

    def upload_file_from_ext_resource(self, path: str, ext_url: str) -> dict:
        url: str = f'{self.base_url}/v1/disk/resources/upload'
        params: dict = {'path': path, 'url': ext_url}
        resp: Response = requests.post(url, headers=self.headers, params=params)
        return resp.json()

    def get_dir_on_disk_info(self, dir_name: str) -> Response:
        url: str = f'{self.base_url}/v1/disk/resources'
        params: dict = {'path': dir_name}
        resp: Response = requests.get(url, headers=self.headers, params=params)
        return resp

    def create_json_file(self, path_to_file: str, dir_name: str) -> None:
        with open(path_to_file, 'w') as json_file:
            result_list: list = []
            for i in self.get_dir_on_disk_info(dir_name).json()['_embedded']['items']:
                result_list.append({"file_name": str(i['name']), "size": i['size']})
            json.dump(result_list, json_file, indent=4)

    def delete_dir(self, path: str):
        url: str = f'{self.base_url}/v1/disk/resources'
        params: dict = {'path': path}
        resp: Response = requests.delete(url, headers=self.headers, params=params)
        resp.raise_for_status()
        return resp.json()