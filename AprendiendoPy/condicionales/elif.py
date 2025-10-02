ingreso_mensual = 55000
gasto_mensual = 50000

#if anidados y else if (elif)

if ingreso_mensual > 10000: 
    if ingreso_mensual - gasto_mensual < 0:
        print("Estas en bancarrota")
    elif ingreso_mensual - gasto_mensual > 3000:
        print("Estas bien")
    else:
        print("Estas gastando mucho")
    
elif ingreso_mensual > 1000:
    print("Estas bien economicamente en latam")
    
elif ingreso_mensual > 500: 
    print("Estas bien en Argentina")
    
elif ingreso_mensual > 100:
    print("Estas bien en venezuela")
    
else: 
    print("Sos pobre")
