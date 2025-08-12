import requests, json, time
from parsel import Selector
from apscheduler.schedulers.background import BackgroundScheduler

def fetch_and_extract(url, selector):
    html = requests.get(url, timeout=10).text
    sel = Selector(text=html)
    value = sel.css(selector).xpath('string()').get('').strip()
    return value

def job():
    cfg = json.load(open('config.json','r', encoding='utf-8'))
    for t in cfg['targets']:
        try:
            value = fetch_and_extract(t['url'], t['selector'])
            print(f"[{t['label']}] -> {value}")
        except Exception as e:
            print('Erro:', e)

if __name__ == '__main__':
    sched = BackgroundScheduler()
    sched.add_job(job, 'interval', minutes=1)
    sched.start()
    print('Watcher rodando. Ctrl+C para sair.')
    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        pass
