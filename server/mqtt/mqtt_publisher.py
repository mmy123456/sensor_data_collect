import json, time, paho.mqtt.client as mqtt

class MqttPublisher:
    def __init__(self, host="localhost", port=1883, username=None, password=None, client_id=""):
        self.client = mqtt.Client(client_id=client_id, clean_session=True, protocol=mqtt.MQTTv311)
        self.host, self.port, self.username, self.password = host, port, username, password

    def connect(self):
        if self.username and self.password:
            self.client.username_pw_set(self.username, self.password)
        self.client.connect(self.host, self.port, 60)
        self.client.loop_start()

    def disconnect(self):
        self.client.loop_stop()
        self.client.disconnect()

    def publish(self, topic, payload, qos=0, retain=False):
        if isinstance(payload, (dict, list)):
            payload = json.dumps(payload, ensure_ascii=False)
        self.client.publish(topic, payload, qos=qos, retain=retain)


if __name__ == "__main__":
    import argparse, random
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="43.245.198.238")
    parser.add_argument("--port", type=int, default=1883)
    parser.add_argument("--username", default="mmy")
    parser.add_argument("--password", default="mmy123456")
    parser.add_argument("--topic", default="test/data")
    parser.add_argument("--message")
    parser.add_argument("--qos", type=int, choices=[0, 1, 2], default=0)
    parser.add_argument("--retain", action="store_true")
    parser.add_argument("--count", type=int, default=1)
    parser.add_argument("--interval", type=float, default=1)
    args = parser.parse_args()

    p = MqttPublisher(args.host, args.port, args.username, args.password)
    try:
        p.connect()
        time.sleep(.5)
        for i in range(args.count):
            payload = args.message or {"id": i + 1, "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                                       "value": round(random.uniform(10, 100), 2),
                                       "status": random.choice(["ok", "warning", "error"])}
            p.publish(args.topic, payload, args.qos, args.retain)
            if i < args.count - 1:
                time.sleep(args.interval)
        print(f"完成！共发送 {args.count} 条消息到 {args.topic}")
    except KeyboardInterrupt:
        print("\n退出")
    except Exception as e:
        print(f"错误: {e}")
    finally:
        p.disconnect()
