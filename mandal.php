<?php
header("Access-Control-Allow-Origin: *");
if (session_status() === PHP_SESSION_NONE) {
    session_start();
}

include 'dbcon.php';

if (!isset($_SESSION['ACNO'])) {
    header('Location: urjalogin.php');
    exit();
}

// Get session values
$cdate      = $_SESSION['TODAY'];
$name       = $_SESSION['EMPNAME'];
$acno       = $_SESSION['ACNO'];
$pfno       = $_SESSION['PFNO'];
$nominee    = $_SESSION['NOMINEE'];
$branch     = $_SESSION['BRANCH'];

$fcdate = date('Y-m-d', strtotime($cdate));
$today = date('Y-m-d');
?>
<!DOCTYPE html>
<html lang="en">

<head>
   <meta http-equiv="X-UA-Compatible" content="IE=edge" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/dist/css/bootstrap.min.css" rel="stylesheet" />
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.3/css/all.min.css" />
    <!-- Google Fonts for enhanced typography -->
    <link href="https://fonts.googleapis.com/css2?family=Eczar:wght@400;500;600&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.9.2/dist/umd/popper.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/dist/js/bootstrap.bundle.min.js"></script>
    <link rel="stylesheet" href="styles.css" />
    <link rel="stylesheet" href="responsive.css">

    <title> Members </title>
    <style>
    /* Enhanced Body and General Styling */
    body {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Martel', serif;
        line-height: 1.6;
        color: #333;
        min-height: 100vh;
    }

    #page-content-wrapper {
        /* align-items: center; */
        display: flex;
        flex-direction: column;
    }

    .col {
        width: 100%;
    }

    /* Table wrapper for scrolling */
    .table-wrapper {
        max-height: 600px;
        overflow-x: auto;
        overflow-y: auto;
        width: 100%;
        height: 100%;
        -webkit-overflow-scrolling: touch;
    }

    /* Table base styling */
    table {
        width: 100%;
        border-collapse: collapse;
    }

    .table td,
    .table th {
        border: 2px solid #ccc !important;
    }

    #responsive-table {
        width: 100%;
        border-collapse: collapse;
        border: 2px solid #ccc;
    }

    /* Sticky Header Styling */
    #responsive-table thead th {
        position: sticky;
        top: 0;
        background-color: #418d29 !important;
        color: white;
        z-index: 2;
        padding: 10px;
        border: 2px solid #ccc;
        white-space: nowrap;
        text-align: left;
    }

    /* Table cell content */
    #responsive-table td,
    #responsive-table th {
        padding: 10px;
        white-space: nowrap;
        vertical-align: top;
        border: 2px solid #ccc;
    }

    /* Responsive: horizontal scroll for smaller screens */
    @media (max-width: 768px) {
        .table-wrapper {
            overflow-x: auto;
            display: block;
        }

        #responsive-table {
            display: block;
        }
    }

    /* Hide mobile (vertical) layout by default */
    .vertical-mobile-table {
        display: none;
    }

    /* On screens <= 768px: switch layout, adjust spacing & remove borders/shadows */
    @media (max-width: 768px) {
        /* Hide default desktop table */
        #responsive-table {
            display: none !important;
        }

        .vertical-mobile-table.td{
            background: transparent !important;
        }

        /* Show vertical mobile layout */
        .vertical-mobile-table {
            display: block;
            width: 100%;
            padding: auto;
            overflow-y: auto;
            border: none !important;
            margin-top: 10px !important;
        }

        /* Mobile table styling */
        .vertical-mobile-table table {
            width: auto;
            height: auto;
            max-height: max-content;
            max-width: 100%;
            background: transparent;
            border-radius: 4px;
        }

        .vertical-mobile-table tr {
            display: flex;
        }

        .vertical-mobile-table th,
        .vertical-mobile-table td {
            padding: 10px;
            font-size: 14px;
            box-sizing: border-box;
        }

        .vertical-mobile-table th {
            flex-basis: 45%;
            background-color: #418d29;
            color: white;
            text-align: left;
            font-weight: bold;
            min-width: 120px;
            position: sticky;
            left: 0;
            z-index: 1;
            border-right: 1px solid #fff;
        }

        .vertical-mobile-table td {
            flex-basis: 55%;
            background: white !important;
            text-align: center;
            overflow-wrap: break-word;
            color: black;
            border-right: 1px solid black !important;
        }

        .col{
            margin: 0 !important;
        }

        /* Optional: remove shadows/borders from container */
        .table-wrapper,
        .card {
            height: 100%;
            width: 95% !important;
            padding: 0 !important;
            box-shadow: none !important;
            background: transparent !important;
        }

        /* Remove table border styling for desktop table in case it gets rendered */
        .responsive-table {
            border-top: none !important;
            border-bottom: none !important;
            width: 100% !important;
        }

        .responsive-table tr,
        .responsive-table td,
        .responsive-table th {
            border: none !important;
        }
    }

    /* Enhanced Main Content Styling */
    .main-content {

        border-radius: 20px;
        /* box-shadow: 
            20px 20px 60px #bebebe,
            -20px -20px 60px #ffffff; */
        margin: 30px auto;
        padding: 40px;
        max-width: 1000px;
        text-align: center;
        font-family: "Eczar", serif;
        position: relative;
        overflow: hidden;
    }

    

    .main-content p:first-child {
        font-size: 28px;
        font-weight: 800;
        color: #2c5530;
        margin-bottom: 15px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        line-height: 1.4;
    }

    .main-content p:nth-child(2) {
        font-size: 20px;
        font-weight: 600;
        color: #418d29;
        margin-bottom: 20px;
        padding: 10px 20px;
        background: rgba(65, 141, 41, 0.1);
        border-radius: 25px;
        display: inline-block;
    }

    .main-content p:nth-child(3) {
        font-size: 24px;
        font-weight: 700;
        color: #d9534f;
        margin-bottom: 30px;
        text-decoration: underline;
        text-decoration-color: #418d29;
        text-underline-offset: 8px;
    }

    /* Enhanced Image Styling */
    #members_img {
        width: 100%;
        max-width: 800px;
        height: auto;
        border-radius: 15px;
        box-shadow: 
            0 20px 40px rgba(0,0,0,0.15),
            0 10px 20px rgba(0,0,0,0.1);
        margin: 30px 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 5px solid #fff;
    }

    #members_img:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 
            0 30px 60px rgba(0,0,0,0.2),
            0 15px 30px rgba(0,0,0,0.15);
    }

    /* Enhanced Address Section */
    #address {
        background: linear-gradient(135deg, #f8f9fa, #e9ecef);
        border-left: 6px solid #418d29;
        border-radius: 0 15px 15px 0;
        padding: 25px 30px;
        margin: 40px 0 20px 0;
        text-align: left;
        font-family: "Martel", serif;
        font-size: 16px;
        font-weight: 400;
        line-height: 1.8;
        color: #495057;
        box-shadow: 
            5px 5px 15px rgba(0,0,0,0.1),
            -2px -2px 10px rgba(255,255,255,0.8);
        position: relative;
    }

    #address::before {
        content: 'ЁЯУМ';
        position: absolute;
        top: 15px;
        right: 20px;
        font-size: 24px;
        opacity: 0.3;
    }

    #address br {
        margin-bottom: 8px;
    }

    /* Header Adjustment & Justification */
    .header-bar {
        font-family: 'Segoe UI', sans-serif;
        position: relative;
        top: 10px;
    }

    .date-text {
        font-weight: 400;
    }

    /* Responsive Design Enhancements */
    @media (max-width: 768px) {
        .main-content {
            margin: 15px;
            padding: 25px 20px;
            border-radius: 15px;
        }

        .main-content p:first-child {
            font-size: 22px;
            line-height: 1.3;
        }

        .main-content p:nth-child(2) {
            font-size: 16px;
            padding: 8px 15px;
        }

        .main-content p:nth-child(3) {
            font-size: 20px;
        }

        #address {
            margin: 10px 0 15px 0;
            padding: 20px;
            font-size: 14px;
            border-radius: 10px;
            border-left: 4px solid #418d29;
        }

        #members_img {
            border-radius: 10px;
            margin: 20px 0;
        }

        .navbar .nav-link span {
            font-size: 0.95rem;
        }

        .navbar .text-success {
            font-weight: 600;
        }

        .date-text {
            font-weight: lighter !important;
        }
    }

    /* Additional Visual Enhancements */
    .main-content p {
        transition: color 0.3s ease;
    }

    .main-content p:hover {
        color: #418d29;
    }

    /* Smooth scrolling */
    html {
        scroll-behavior: smooth;
    }

    /* Loading animation for image */
    #members_img {
        opacity: 0;
        animation: fadeInUp 1s ease forwards;
        animation-delay: 0.5s;
    }

    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Content animation */
    .main-content {
        opacity: 0;
        animation: slideInFromTop 0.8s ease forwards;
    }

    @keyframes slideInFromTop {
        from {
            opacity: 0;
            transform: translateY(-50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Print styles */
    @media print {
        body {
            background: white;
        }
        
        .main-content {
            box-shadow: none;
            border: 1px solid #ccc;
        }
        
        #members_img {
            box-shadow: none;
            border: 1px solid #ccc;
        }
    }

     /* Styling for the additional images */
.image-gallery {
    display: flex; /* To arrange images side by side */
    gap: 20px; /* Space between images */
    justify-content: center;
    margin-top: 20px;
}

.additional-image {
    width: 300px; /* Adjust the size as needed */
    height: auto;
    border-radius: 10px;
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.additional-image:hover {
    transform: scale(1.05);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
}

    </style>
</head>

<body>



<?php include 'member-header.php'; ?> 
    
<div class="main-content"> 
    <p> 
   विद्युत कर्मचारी को-ऑप. क्रेडीट सोसायटी लि. अमरावती.</p>
     <p style="font-size: 20px;">
      र.नं. १३८५, ऊर्जाभवन, मॉडेल रेल्वे स्टेशन समोर,अमरावती.
</p>
<p style="font-size: 20px;"> दूरध्वनी : ०७२१-२६६३१९४</p> 
<p style="font-size: 20px;">
   Email ID: vidyutkarmachariamt@gmail.com 
</p>



   
   
    
    <img id="members_img" src="Sanchalak Manal.jpg" alt="Members Image" > 
    <div class="image-gallery">
        <img class="additional-image" src="Sanchalak Manal1.jpg" alt="Second Image">
        <img class="additional-image" src="Sanchalak Manal2.jpg" alt="Third Image">
    </div>
    </div>
            


    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        var el = document.getElementById("wrapper");
        var toggleButton = document.getElementById("menu-toggle");

        toggleButton.onclick = function () {
            el.classList.toggle("toggled");
        };
    </script>
</body>

</html>

