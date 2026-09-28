#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

int main(){

    int     	*a, *b, *c;
    int		order, i, j, k;
    
    order = 1000;
   
    // creating matrices
    a = (int *) calloc((order*order), sizeof(int));
    b = (int *) calloc((order*order), sizeof(int));
    c = (int *) calloc((order*order), sizeof(int));

    // filling up them
    k = 1;
    for(i = 0; i < order; i++) 
    {
       for(j=0; j < order; j++)  
       {
          a[i*order+j] = b[i*order+j] = k;
       } 
       k++;
    }

    #pragma omp parallel for collapse(2)
    for(int i=0; i<order; i++){
        for(int j=0; j<order; j++){
            c[i*order + j] = 0;

            for(int k=0; k<order; k++){
                c[i*order + j] += a[i*order + k]*b[k*order + j];
            }
        }
    }

}

//esse eh meu