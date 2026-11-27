# EX01 Developing a Simple Webserver
## Date:27-11-2026

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
```HTML
<html>
    <head>
        <title>simple webserver</title>
        <h1>SIMPLE WEBSERVER-26017307-SANJANA K</h1>
        <style>
            table{
                border-collapse:collapse ;
                width:70%
                margin:30px auto;

            }
            th,td{
                border: 1px solid#333;
                padding: 10px 14px;
                text-align: left;
            }
            
            
        </style>
    </head>
    <body style="background-color: lightblue;">
        <table style="background-color: azure;">
            <tr>
                <th>Sl.no</th>
                <th>Device name</th>
                <th>Specification</th>   
        
            </tr>
            <tr>
                <td>1.</td>
                <td>CPU</td>
                <td>Intel(R) Core(TM) 5 210H (2.20 GHz)</td>

            </tr>
            <tr>
                <td>2.</td>
                <td>Installed RAM</td>
                <td>16.0 GB (15.7 GB usable)</td>
            </tr>
            <tr>
                <td>3.</td>
                <td>Graphics Card</td>
                <td>Intel(R) Graphics (128 MB)</td>
            </tr>
            <tr>
                <td>4.</td>
                <td>Storage</td>
                <td>116 GB of 477 GB used</td>
            </tr>
            <tr>
                <td>5.</td>
                <td>Device ID</td>
                <td>484A2AA5-06F0-4FB8-9555-BF722F08DA4F</td>
            </tr>
            <tr>
                <td>6.</td>
                <td>Product ID</td>
                <td>00342-42954-11523-AAOEM</td>
            </tr>
            <tr>
                <td>7.</td>
                <td>System Type</td>
                <td>64-bit operating system, x64-based processor</td>
            
            </tr>
            <tr>
                <td>8.</td>
                <td>Pen and Touch</td>
                <td>No pen or touch input is available for this display</td>
            </tr>
    
        </table>
    </body>
</html>
```


## OUTPUT:
<img width="1917" height="1077" alt="Screenshot 2026-11-27 115225" src="https://github.com/user-attachments/assets/32dcb4c2-7880-4628-a0dd-3b7e2f4df8c2" />



## RESULT:
The program for implementing simple webserver is executed successfully.
