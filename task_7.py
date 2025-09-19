def digit_root(num):
    
    if type(num) == int and num <= 10**7:
        while True:
            if len(str(num))>1:
                root = 0
                for i in str(num):
                    root += int(i)
                num = root
            else:
                break
    print(root)

digit_root(889987)
            
        
    
    
