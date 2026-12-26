

void decode1(long* xp, long *yp, long * zp){

    long r8 = *xp;
    long rcx = *yp;
    long rax = *zp;

    *yp = r8;
    *zp = rcx;
    *xp = rax;
}

short arith3(short x, short y, short z){
    short p1 = y | x;
    short p2 = p1 >> 9;
    short p3 = ~p2;
    short p4 = p3;
    return p4;
}

void cond(short a, short *p){
    if (a & a){
        goto L1;
    }

    if (*p >= a)
        goto L1;

    *p = a;

    L1:
        return;
}


int lt_cnt = 0;
int ge_cnt = 0;

long absdiff_se(long x, long y){
    if (x >= y){
        goto L2;
    }

    lt_cnt++;
    int p1 = y;
    int p2 = p1-x;
    
    goto L3;

    L2: 
        ge_cnt++;
        int p1 = x;
        int p2 = p1-y;

    L3:
        return p2;



}



short test(short x, short y, short z){
    short val = y+z-x;
    if (z <= 5){
        if (z < 3){ // L2
            val = val;
        }
        else{ 
            val = z/y;
        }

    } else if (z <= 2){ // L3
        val = x/y;
    }

    //l4
    return val/y;
}