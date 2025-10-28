import requests

class ApiError(Exception):
    def __init__(self, response, message):
        self.response = response
        self.status_code = response.status_code
        self.message = message

    def __str__(self, *args, **kwargs):
        return f'{self.status_code}: {self.message}'

def solve(text: str):
    url = 'http://127.0.0.1:8000/v1/solve'
    data = {'equation': text}
    response = requests.post(url, json=data) #ответочка сервера

    if response.status_code == 200:
        return response.json()
    else:
        raise ApiError(response=response, message="Не удалось решить уравнение. Ошибка сервера")

# if __name__ == '__main__':
#     print(solve())


