class Cat:
    def __init__(self, _type: str):
        self.base_url: str = 'https://cataas.com/'
        self._type = _type


    def prepare_cat_download_url(self, text: str) -> str:
        return f'{self.base_url}cat/{self._type}/says/{text}'
