import numpy  

def main():
    matrix_1= numpy.array([
        [2, 5, 7],
        [1, 2, 3],
        [7, 8, 2]
        ])

    print (f"this is the matrix \n {matrix_1} \n");

    matrix_2=  numpy.array([
        [8, 5, 3],
        [9, 8, 7],
        [3, 2, 8]
        ])
    
    print (f"this is the matrix 2\n {matrix_1 + matrix_2} \n");

    matrix_3=  numpy.array([
        [8, 5, 3]
        ])
    
    print (f"this is the matrix 3 \n {matrix_1 - matrix_3} \n");
    
    # matrix_4=  numpy.array([
    #     [8, 5, 3],
    #     [1, 1, 1]  
    #     ])
    
    # print (f"this is the matrix \n {matrix_1 + matrix_4} \n");


    matrix_5=  numpy.array([
        [2]
        ])
    
    print (f"this is the matrix 5 \n {matrix_1 - matrix_5} \n");

    matrix_6 =  numpy.array([
        [2, 2, 2],
        [1, 1, 1],
        [0, 0, 0]
        ])
    
    print (f"this is the matrix 6 \n {matrix_1@matrix_6} \n");

    print (f"this is the matrix 7 \n {matrix_1 * 2} \n");

   

if __name__ == "__main__":
    main()