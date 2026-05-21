import json, signal, sys, logging
import paho.mqtt.client as mqtt

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
log = logging.getLogger('mqtt')


class MqttSubscriber:
    def __init__(self, host="localhost", port=1883, topic="#", qos=0, username=None, password=None):
        self.client = mqtt.Client(clean_session=True, protocol=mqtt.MQTTv311)
        self.client.reconnect_delay_set(min_delay=1, max_delay=120)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.topic, self.qos = topic, qos
        self.host, self.port, self.username, self.password = host, port, username, password
        signal.signal(signal.SIGINT, lambda *_: self._stop())
        signal.signal(signal.SIGTERM, lambda *_: self._stop())

    def _on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            client.subscribe(self.topic, self.qos)
            log.info(f'已连接, 订阅: {self.topic}')
        else:
            log.error(f'连接失败: {rc}')

    def _on_disconnect(self, client, userdata, rc):
        if rc != 0:
            log.warning('连接断开, 自动重连中...')

    def _on_message(self, client, userdata, msg):
        try:
            data = json.loads(msg.payload)
        except (json.JSONDecodeError, UnicodeDecodeError):
            data = msg.payload.decode('utf-8', errors='replace')
        log.info(f'[{msg.topic}] {json.dumps(data, ensure_ascii=False) if isinstance(data, (dict, list)) else data}')

    def _stop(self):
        log.info('正在退出...')
        self.client.disconnect()
        self.client.loop_stop()
        sys.exit(0)

    def run(self):
        if self.username and self.password:
            self.client.username_pw_set(self.username, self.password)
        self.client.connect(self.host, self.port, 60)
        log.info(f'启动完成, {self.host}:{self.port}')
        self.client.loop_forever()


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--host', default='43.245.198.238')
    p.add_argument('--port', type=int, default=1883)
    p.add_argument('--topic', default='#')
    p.add_argument('--qos', type=int, choices=[0, 1, 2], default=0)
    p.add_argument('--username', default='mmy')
    p.add_argument('--password', default='mmy123456')

    MqttSubscriber(**vars(p.parse_args())).run()
