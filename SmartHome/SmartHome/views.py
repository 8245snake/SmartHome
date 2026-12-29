#!/usr/bin/python3
# -*- Coding: utf-8 -*-

from flask import Flask,request,abort,jsonify ,render_template
from SmartHome import app
from SmartHome.api import callAPI

@app.route('/')
def home():
    #特に何もしない
    return "Hello!", 200

@app.route('/iot',methods=["POST"])
def endpoint():
    try:
        dic = request.json
        target = dic['target'] if 'target' in dic else ''
        switch = dic['switch'] if 'switch' in dic else ''
        color = dic['color'] if 'color' in dic else ''
        return callAPI(target, switch, color)
    except:
        return "ERROR", 500

if __name__ == '__main__':
    pass