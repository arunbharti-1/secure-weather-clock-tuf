import {useEffect, useState} from "react";


function Clock(){

    const [time,setTime]=useState(new Date());


    useEffect(()=>{

        const timer=setInterval(()=>{

            setTime(new Date());

        },1000);


        return ()=>clearInterval(timer);

    },[]);



    return (

        <div className="clock-box">

            <h1>
                Secure Weather Clock
            </h1>


            <h2>
                {
                 time.toLocaleTimeString()
                }
            </h2>


            <p>
              Version 1.0
            </p>

        </div>

    );

}


export default Clock;