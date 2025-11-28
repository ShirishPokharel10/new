// let x = prompt("Enter a number");
// if(x%5===0){
//     console.log('The number is divisible by 5');
// }else{
//     console.log('The number is not divisible by 5');
// }

// let i = 0;
// // for (i ; i<=100; i++){
// //  console.log("Value",i);
// // };
// // for (i ; i<=100; i++){
// //    if (i%2===0){
// // console.log("Even",i);
// //    };
// //    };
// let gamenum=30;
// let guessnum = prompt("Guess the number");
// // if(guessnum==gamenum){
// //     console.log("Yes!! you guessed correct");
// // }else {
// // console.log("oops, try again");
// // }
// while(guessnum!= gamenum ){
//     guessnum = prompt("you guess wrong number ,Guess the number again");

// }
// console.log("Yes!! you guessed correct");

// let marks = [85,97,44,37,76,60];
// let sum = 0;
// for(let val of marks){
//     console.log("marks:",val);
//     sum=sum+val;
// }

//     console.log("sum",sum);
//     let average= sum/marks.length;
//     console.log(`Average:${average}`);


    // let price =[250,645,300,900,50];
    // let i=0;
    // for(let nprice of price){
    //     console.log("Price:" , nprice);
    //     d=nprice/10;
    //     price[i]= price[i]-d;
    //     i++;
        
    // };
    // console.log(`Discount price is ${price}`)
    
    // let price =[250,645,300,900,50];
    // for(i=0; i<price.length;i++){
    //     d=price[i]/10;
    //     price[i] = price[i]-d;    

    // };
    // console.log(`Discount price is ${price}`);


    // let companies=["Bloomberg","Microsoft","Uber","Google","IBM","Netflix"];
    // companies.shift();
    // companies.splice(1,1,"Ola");
    // companies.push("Amazon");

    // console.log("a" ,companies);

    // function string(x){
    //     let numc=0;
    //     for(let count of x){
    //         console.log(count);
    //         if(count==='a'||count==='e'||count==='i'|| count==='o'||count==='u' ){
    //             numc++;
                
    //         };
            
    //     };
       
    //     console.log(numc);   
    // };
    // string("shirish");

    // let string=(x)=>{
    //     let numc=0;
    //     for(let count of x){
    //         console.log(count);
    //         if(count==='a'||count==='e'||count==='i'|| count==='o'||count==='u' ){
    //             numc++;
                
    //         };
            
    //     };
       
    //     console.log(numc);   
    // };
    // string("hello");

    // let arr = [1,2,5,6,8];
    // arr.forEach((val)=>{
    //     val= val**2
    //     console.log(val)

    // });

    // let marks=[95,89,90,23,99,56,96]
    // let fmarks=marks.filter((marks)=>{
    //     return marks>90;
    // });
    // console.log(fmarks);


//     let n=prompt("enter a number");
//     let arr=[];
//     for(i=1;i<=n;i++){
//         arr[i-1]=i;
        
//     };
//     let s=arr.reduce((ini,curr)=>{
//          return ini + curr;
         
//     })
//     let m=arr.reduce((ini,curr)=>{
//         return ini * curr;
        
//    });
//     console.log(s);
//     console.log(m);
//     console.log(arr);
   

// let modeBtn = document.querySelector('#mode');
// let currentM= 'light';

// modeBtn.addEventListener('click',()=>{
// if(currentM==='light'){
//     currentM='dark';
//     document.querySelector("body").style.backgroundColor='Black';
//     console.log(currentM);
// }else{
//     currentM='light';
//     document.querySelector("body").style.backgroundColor='white';
//     console.log(currentM);
// }

// });

class user{
    constructor(name,email){
        this.name=name;
        this.email=email;
    };
    
    viewData(){
        console.log("this is new data");
    }
    
};
let user1= new user('this','email');
class admin extends user{
    constructor(){
        super('shirish','siri@gmsil.com');
    }
    editData(){
        console.log('edit data');
    };
};
let admin1 =new admin('admin');