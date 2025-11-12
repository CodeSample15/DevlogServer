from flask import Flask, jsonify
from flask_cors import CORS
import base64
import glob
import os

DEVLOG_FOLDER = 'devlogs/'

app = Flask(__name__)
CORS(app)

@app.route('/TENTF/log/<int:log_id>', methods=['GET'])
def get_log(log_id):
	devlog_path = f'{DEVLOG_FOLDER}log_{log_id}/'
	if os.path.isdir(devlog_path):
		#build json object to return
		try:
			with open(devlog_path + 'content.md', 'r') as f:
				devlog_text = f.read()

			devlog_images = []
			paths = glob.glob(devlog_path + 'images/*.png')
			paths.extend(glob.glob(devlog_path + 'images/*.jpg'))
			for image_path in paths:
				with open(image_path, 'rb') as img:
					devlog_images.append(str(base64.b64encode(img.read()), 'utf-8'))

			return jsonify({'log': 
						{
							'text': devlog_text, 
							'images': devlog_images
						}
					})
		except Exception as e:
			print('Error! : ' + str(e))
			return jsonify({'log': 'LOG MISSING OR MISFORMATTED'})
	else:
		#TODO: maybe make a more elegant way of handling this maybe
		return jsonify({'log': 'LOG NOT FOUND'})

@app.route('/TENTF/log_count', methods={'GET'})
def get_log_count():
	return jsonify({'count': len(glob.glob(f'{DEVLOG_FOLDER}log_?' + os.path.sep))})

if __name__=='__main__':
	app.run(host='0.0.0.0')
