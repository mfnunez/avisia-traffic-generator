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
```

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
# You need to instal Google cloud sdk
# Follow thie official guide : https://cloud.google.com/sdk/docs/install

# Push the image to Container Registry
docker pull selenium/standalone-chrome
docker image tag selenium/standalone-chrome eu.gcr.io/avisia-traffic-generator/standalone-chrome
docker push eu.gcr.io/avisia-traffic-generator/standalone-chrome

# Deploy container
gcloud run deploy selenium-standalone --image eu.gcr.io/avisia-traffic-generator/standalone-chrome --port 4444 --memory 2G

# Optionally proxies service
# More info into the documentation : https://cloud.google.com/run/docs/authenticating/developers
gcloud beta run services proxy selenium-standalone --project avisia-traffic-generator
```
## Usage

A few examples of useful commands and/or tasks.

```
$ First example
$ Second example
$ And keep this in mind
```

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

## To Do
  * push gitlab
  * Ajout au panier (fiche / modal)
  * operationaliser sous GCP (Docker, VM, Scheduler ...)

## Backlog
  * Checkout 
  * Session
  * Filtre produit
  * Mon compte
  * Internal Search
  * Levier marketing / launding page


## Licence