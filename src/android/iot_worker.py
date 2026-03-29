import paho.mqtt.client as mqtt
import os, subprocess
def on_message(client, userdata, msg):
    print(f"[*] Signal: {msg.topic}")
client = mqtt.Client()
client.on_message = on_message
client.connect("127.0.0.1", 1883, 60)
client.subscribe("sov/#")
client.loop_forever()
