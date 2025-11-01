
"""1. Méthode de dichotomie"""


def dichotomie (f,x,y,seuil):
        
        if f(y) == 0 :
            s = y
        else:
            
            while abs(y-x)>=seuil and f(x)*f(y) < 0 :
                s = (x+y)/2 
            
                if f(x)*f(s) < 0 :
                    y = s
                else:
                    x = s
        return s



"""2.methode de balayage"""

# But: trouver l'intervalle [x_i, x_i+1] dans [a,b] où la fonction f(x) change de signe, ainsi que la valeur.

# paramètres : 
    # f: la fonction à étudier 
    # a,b : les bornes de l'inetrvalle
    # pas : incrément de balayage
    
# Retourne:
    #la liste des intervalles [x_i, x_i+1] où f change de signe et la valeur

def balayage (f, a, b, pas):
  
    x=a
    
    if x + pas <= b:  
        
        while f(x)*f(x+pas) > 0:
            
            x = x + pas
            
        print(f"changement de signe entre [{x:.2f}, {x+pas:.2f}]")
        S = x + pas/2
    
    return S




""" 3. Methode de Lagrange"""

def Lagrange (f, x_0, x_1, eps):
    
    S = x_0
    
    if f(x_1) == 0:
        S = x_1
    else: 
        while f(x_0)*f(x_1) < 0 and abs(x_0 - x_1) >= eps :
            
            S = (x_0*f(x_1) - x_1*f(x_0)) / (f(x_1) - f(x_0))
            
            if f(S)*f(x_1) < 0 :
                x_0 = S
            else:
                x_1 = S
                
            return S           
            

