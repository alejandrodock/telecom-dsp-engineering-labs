#include <stdio.h>
#include <stdlib.h>
// Estudiante Guido Rodrigo Chambi Coaquira
// ETN 506
// Fecha 22/10/2021
// Estabilidad segun Routh

int main(int argc, char *argv[]) 
{
	int a, b, n, i, j, k;
	float b1, M[50][50], C[50];
	printf("introducir grado del polinomio ");
	scanf("%d",&n);
	printf("introducir coeficientes del polinomio\n");
	for(i=0;i<=n;i++)
	{
		a=n-i;
		printf("coeficiente de S^%d ",a);
		scanf("%f",&C[i]);
	}
	for(i=0;i<=n;i++)
	{
		for(j=0;j<=n;j++)
		{
			M[i][j]=0;
		}
	}
	b=0;
	for(i=0;i<=n/2;i++)
	{
		M[0][i]=C[i*2];
		M[1][i]=C[i*2+1];
	}
	for(i=2;i<=n;i++)
	{
		for(j=0;j<=n/2;j++)
		{
			if(M[i-1][0]!=0)//condicion que evita divicion entre cero
			{
			M[i][j]=(M[i-1][0]*M[i-2][j+1]-M[i-2][0]*M[i-1][j+1])/M[i-1][0];
			}
			else{
			if(M[i-1][1]==0){
				b=2;
				for(k=0;k<=n/2;k++){
					if (n-i-2*k+2>=0){
						M[i-1][k]=(n-i-2*k+2)*M[i-2][k];
					}
				}
				j=n;
				i--;
			}
			else{
				b=1;
				M[i][j]=(0.001*M[i-2][j+1]-M[i-2][0]*M[i-1][j+1])/0.001;//apoximamos el valor a 0
			}
			}
		}
	}
	if(b>0){
		printf("\nCASO ESPECIAL %d\n",b);
	}
	printf("\n");
	for(i=0;i<=n;i++)
	{
		for(j=0;j<=n/2;j++)
		{
			printf("%.2f	",M[i][j]);
		}
		printf("\n");
	}
	b=0;
	for(i=0;i<n;i++){
		if(M[i][0]*M[i+1][0]==0){
			if(M[i][0]==0){
				if(M[i+1][0]<0){
					b++;
				}
			}
			else{
				if(M[i][0]<0){
					b++;
				}
			}
		}
		else{
			if(M[i][0]*M[i+1][0]<0){
				b++;
			}
		}
	}
	if(b==0){
		printf("\nEl sitema ES estable, ya que no existen cambios de signos\n");
	}
	else{
		printf("\nEl sistema NO ES estable, ya que hay %d cambios de signo\n",b);
	}
	return 0;
}
