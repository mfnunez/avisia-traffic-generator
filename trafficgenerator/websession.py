import random
from selenium.webdriver.common.by import By

class WebSession:
    def __init__(self, driver, homepage, nPurchaseMax, purchaseWeights, categorySelector, catProba):
        self.driver = driver
        self.homepage = homepage
        self.nPurchaseMax = nPurchaseMax
        self.purchaseWeights = purchaseWeights
        self.categorySelector = categorySelector
        self.catProba = catProba
        
        self.configState = False
        self.nPurchase = None
        self.nVisit = None
        self.iBasket = None
        
    def __purchase(self):
        return random.choices(range(self.nPurchaseMax), weights=self.purchaseWeights)[0]
    
    def __visit(self):
        return random.randint(self.nPurchase+1, (self.nPurchase+1)*2)
    
    def __basket(self):
        return sorted(random.sample(range(self.nVisit), self.nPurchase))
    
    def initSession(self):
        self.configState = True
        self.nPurchase = self.__purchase()
        self.nVisit = self.__visit()
        self.iBasket = self.__basket()
    
    def execute(self):
        if self.configState:
            categoryState = False
            # Go to homepage
            self.driver.get(self.homepage)
            # Navigate into the website
            for i in range(self.nVisit):
                if not categoryState:
                    categoryState = random.choices([True, False], weights=[self.catProba, 1-self.catProba])[0]
                    if categoryState:
                        self.driver.find_element(By.CSS_SELECTOR, self.categorySelector).click() # Go to all products page
                        
                
                
                
                
    
    def __str__(self):
        if self.configState:
            if self.nPurchase == 0:
                return f"The session will visit {self.nVisit} item(s) and will buy {self.nPurchase}"
            elif self.nPurchase == 1:
                pBasket = self.iBasket[0] + 1
                return f"The session will visit {self.nVisit} item(s) and will buy {self.nPurchase}, it will select the number {pBasket}."
            else:
                pBasket = ' ,'.join([str(x + 1) for x in self.iBasket[:-1]]) + f" and {str(self.iBasket[-1] + 1)}"  
            return f"The session will visit {self.nVisit} item(s) and will buy {self.nPurchase}, it will select numbers {pBasket}."
        return f"You need to initiate config session with the .initConfig() method !!"
