# Avisia Web Traffic

Simulate web traffic on the Avisia ecommerce training [website](https://avisia-tools.fr/site-formation-ecommerce/).

## Getting Started

These instructions will get you a copy of the project up and running on your local machine for development and testing purposes. See deployment for notes on how to deploy the project on a live system.

### Prerequisites

The things you need before installing the software.

* You need Python installed on your computer
* The project uses Docker for the webdriver, so you need to install it and activate it if needed

### Installation

A step by step guide that will tell you how to get the development environment up and running.

Firstly you need to clone the project and install python dependencies
```bash
# Clone the project
git clone ...
cd avisiawebtraffic

# Create dedicated env and activate it
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file for envorinment variable
echo 'WEBDRIVER_HOST="URL"
WEBDRIVER_REMOTE="YES/NO"
GOOGLE_APPLICATION_CREDENTIALS="PATH_TO_CREDENTIALS"' > .env
```

## Usage

To simulate web browser we use container, you can proceed in two different ways : 
  * you can run it locally with docker 
  * or you can run it into the corresponding GCP project via Cloud Run

**Docker solution**
```bash
# Launch webdriver container
# Intel/Amd processor
docker run -d -p 4444:4444 -p 7900:7900 --shm-size="2g" selenium/standalone-chrome

# ARM processor (Mac M1, Raspberry, ...)
docker run -d -p 4444:4444 -p 7900:7900 --shm-size="2g" seleniarm/standalone-chromium
```

**Cloud Run solution**
```bash
# You need to install the Google Cloud SDK
# Follow this official guide : https://cloud.google.com/sdk/docs/install

# [Public] Deploy selenium container from docker hub
gcloud run deploy selenium-hub-chrome \
  --image=selenium/standalone-chrome \
  --allow-unauthenticated \
  --port=4444 \
  --memory=2Gi \
  --clear-vpc-connector \
  --ingress=all \
  --region=europe-west1 \
  --project=avisia-traffic-generator \
  --set-env-vars SE_NODE_SESSION_TIMEOUT=10000


# [Private] Deploy selenium container from docker hub
gcloud run deploy selenium-hub-chrome \
  --image=selenium/standalone-chrome \
  --allow-unauthenticated \
  --port=4444 \
  --memory=2Gi \
  --vpc-connector=projects/avisia-traffic-generator/locations/europe-west1/connectors/selenium-vpc \
  --vpc-egress=all-traffic \
  --ingress=internal-and-cloud-load-balancing \
  --region=europe-west1 \
  --project=avisia-traffic-generator

# Optionally proxies service
# More info into the documentation : https://cloud.google.com/run/docs/authenticating/developers
gcloud beta run services proxy selenium-standalone --project avisia-traffic-generator --port=4444

# Deploy calling app to cloud run
docker build -t europe-west1-docker.pkg.dev/avisia-traffic-generator/selenium-calling/selenium-calling .

docker push europe-west1-docker.pkg.dev/avisia-traffic-generator/selenium-calling/selenium-calling

gcloud run deploy selenium-calling \
	--image europe-west1-docker.pkg.dev/avisia-traffic-generator/selenium-calling/selenium-calling \
  --service-account sa-selenium-dev@avisia-traffic-generator.iam.gserviceaccount.com \
  --set-env-vars WEBDRIVER_HOST=https://selenium-hub-chrome-2e6uhopbea-ew.a.run.app/wd/hub \
  --set-env-vars WEBDRIVER_REMOTE=YES \
  --allow-unauthenticated \
  --memory 1G

# Kill active selenium session
curl -X "DELETE" https://<SELENIUM GRID HOST>/session/<sessionId>

```

You can follow the live web session when the algo run on the remote webdriver 
  * Go to the URL of your remote webdriver ('http://localhost:4444' with the previous example)
  * Go to the session tab
  * Click on the camero icon on the live session
  * Enter the password 'secret' when prompted

## Deployment

## Support

## Additionnal Documentation
readme for docker selenium images :
  * [amd64](https://github.com/SeleniumHQ/docker-selenium)
  * [arm](https://github.com/seleniumhq-community/docker-seleniarm)

Official documentation : 
  * [Selenium doc](https://selenium-python.readthedocs.io/index.html)
  * [API doc](https://www.selenium.dev/selenium/docs/api/py/api.html)

Others ressources : 
  * [RealPython - Selenium](https://realpython.com/modern-web-automation-with-python-and-selenium/#motivation-tracking-listening-habits)
  * [Medium - Selenium on GKE](https://medium.com/selenium-grid-on-gcp/pytest-selenium-grid-gcp-using-kubernetes-cluster-a22a240b013)
  * [Selenium on GKE](https://medium.com/@abhidp/deploy-a-selenium-grid-on-google-cloud-platform-using-kubernetes-4ea49747392f)
  * [Selenium on GKE Bis](https://medium.com/selenium-grid-on-gcp/pytest-selenium-grid-gcp-using-kubernetes-cluster-a22a240b013)
  * [Selenium on Cloud Run](https://www.roelpeters.be/how-to-deploy-a-scraping-script-and-selenium-in-google-cloud-run/)
  * [DEV - Selenium on Cloud Run](https://dev.to/googlecloud/using-headless-chrome-with-cloud-run-3fdp)
  * [MOON - Commercial browser automation](https://github.com/aerokube/moon/)
  * [Selenium on K8s](https://www.swtestacademy.com/selenium-kubernetes-scalable-parallel-tests/)
  * [Docker Selenium](https://github.com/SeleniumHQ/docker-selenium)
  * [Selenium remote with auth](https://www.roelpeters.be/how-to-deploy-a-scraping-script-and-selenium-in-google-cloud-run/)
  * [Selenium remote with VPC](https://medium.com/@sutardhiraj98/cloud-run-service-to-service-communication-using-serverless-vpc-connector-3031343ee8a8)
## Contributing
We use a dedicated email for developement purpose
  * email : avisiatrafficgenerator@gmail.com
  * password : Avisia4321!

tag : 
  * utm_source
  * utm_medium
  * utm_campaign
  * [utm_term / utm_content]

Level in GA
  1. Category
  2. Action
  3. Label


## Backlog
  * Checkout 
  * Session
  * Filtre produit
  * Mon compte
  * Internal Search
  * Levier marketing / launding page


## Licence