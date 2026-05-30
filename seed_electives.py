import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()
db = mysql.connector.connect(
    host=os.getenv('DB_HOST', 'localhost'),
    user=os.getenv('DB_USER', 'root'),
    password=os.getenv('DB_PASSWORD', ''),
    database=os.getenv('DB_NAME', 'cgpa_system')
)
cursor = db.cursor()

electives = [
    # Data Science
    ('CCS346', 'Exploratory Data Analysis', 3.0),
    ('CCS360', 'Recommender Systems', 3.0),
    ('CCS355', 'Neural Networks and Deep Learning', 3.0),
    ('CCS369', 'Text and Speech Analysis', 3.0),
    ('CCW331', 'Business Analytics', 3.0),
    ('CCS349', 'Image and Video Analytics', 3.0),
    ('CCS338', 'Computer Vision', 3.0),
    ('CCS334', 'Big Data Analytics', 3.0),

    # Full Stack
    ('CCS375', 'Web Technologies', 3.0),
    ('CCS332', 'App Development', 3.0),
    ('CCS336', 'Cloud Services Management', 3.0),
    ('CCS370', 'UI and UX Design', 3.0),
    ('CCS366', 'Software Testing and Automation', 3.0),
    ('CCS374', 'Web Application Security', 3.0),
    ('CCS342', 'DevOps', 3.0),
    ('CCS358', 'Principles of Programming Languages', 3.0),

    # Cloud Computing
    ('CCS335', 'Cloud Computing', 3.0),
    ('CCS372', 'Virtualization', 3.0),
    ('CCS341', 'Data Warehousing', 3.0),
    ('CCS367', 'Storage Technologies', 3.0),
    ('CCS365', 'Software Defined Networks', 3.0),
    ('CCS368', 'Stream Processing', 3.0),
    ('CCS362', 'Security and Privacy in Cloud', 3.0),

    # Cyber Security
    ('CCS344', 'Ethical Hacking', 3.0),
    ('CCS343', 'Digital and Mobile Forensics', 3.0),
    ('CCS363', 'Social Network Security', 3.0),
    ('CCS351', 'Modern Cryptography', 3.0),
    ('CB3591', 'Engineering Secure Software Systems', 3.0),
    ('CCS339', 'Cryptocurrency and Blockchain Technologies', 3.0),
    ('CCS354', 'Network Security', 3.0),

    # Creative Media
    ('CCS333', 'Augmented Reality/Virtual Reality', 3.0),
    ('CCS352', 'Multimedia and Animation', 3.0),
    ('CCS371', 'Video Creation and Editing', 3.0),
    ('CCW332', 'Digital marketing', 3.0),
    ('CCS373', 'Visual Effects', 3.0),
    ('CCS347', 'Game Development', 3.0),
    ('CCS353', 'Multimedia Data Compression and Storage', 3.0),

    # Emerging Technologies
    ('CCS361', 'Robotic Process Automation', 3.0),
    ('CCS340', 'Cyber security', 3.0),
    ('CCS359', 'Quantum Computing', 3.0),
    ('CCS331', '3D Printing and Design', 3.0),

    # AI and ML
    ('CCS350', 'Knowledge Engineering', 3.0),
    ('CCS364', 'Soft Computing', 3.0),
    ('CCS357', 'Optimization Techniques', 3.0),
    ('CCS348', 'Game Theory', 3.0),
    ('CCS337', 'Cognitive Science', 3.0),
    ('CCS345', 'Ethics And AI', 3.0),

    # Open Electives 1
    ('OAS351', 'Space Science', 3.0),
    ('OIE351', 'Introduction to Industrial Engineering', 3.0),
    ('OBT351', 'Food, Nutrition and Health', 3.0),
    ('OCE351', 'Environment and Social Impact Assessment', 3.0),
    ('OEE351', 'Renewable Energy System', 3.0),
    ('OEI351', 'Introduction to Industrial Instrumentation and Control', 3.0),
    ('OMA351', 'Graph Theory', 3.0),

    # Open Electives 2
    ('OIE352', 'Resource Management Techniques', 3.0),
    ('OMG351', 'Fintech Regulation', 3.0),
    ('OFD351', 'Holistic Nutrition', 3.0),
    ('AI3021', 'IT in Agricultural System', 3.0),
    ('OEI352', 'Introduction to Control Engineering', 3.0),
    ('OPY351', 'Pharmaceutical Nanotechnology', 3.0),
    ('OAE351', 'Aviation Management', 3.0),

    # Open Electives 3
    ('OHS351', 'English for Competitive Examinations', 3.0),
    ('OMG352', 'NGOs and Sustainable Development', 3.0),
    ('OMG353', 'Democracy and Good Governance', 3.0),
    ('CME365', 'Renewable Energy Technologies', 3.0),
    ('OME354', 'Applied Design Thinking', 3.0),
    ('MF3003', 'Reverse Engineering', 3.0),
    ('OPR351', 'Sustainable Manufacturing', 3.0),
    ('AU3791', 'Electric and Hybrid Vehicles', 3.0),
    ('OAS352', 'Space Engineering', 3.0),
    ('OIM351', 'Industrial Management', 3.0),
    ('OIE354', 'Quality Engineering', 3.0),
    ('OSF351', 'Fire Safety Engineering', 3.0),
    ('OML351', 'Introduction to Non-destructive Testing', 3.0),
    ('OMR351', 'Mechatronics', 3.0),
    ('ORA351', 'Foundation of Robotics', 3.0),
    ('OAE352', 'Fundamentals of Aeronautical Engineering', 3.0),
    ('OGI351', 'Remote Sensing Concepts', 3.0),
    ('OAI351', 'Urban Agriculture', 3.0),
    ('OEN351', 'Drinking Water Supply and Treatment', 3.0),
    ('OEE352', 'Electric Vehicle Technology', 3.0),
    ('OEI353', 'Introduction to PLC Programming', 3.0),
    ('OCH351', 'Nano Technology', 3.0),
    ('OCH352', 'Functional Materials', 3.0),
    ('OFD352', 'Traditional Indian Foods', 3.0),
    ('OFD353', 'Introduction to food processing', 3.0),
    ('OPY352', 'IPR for Pharma Industry', 3.0),
    ('OTT351', 'Basics of Textile Finishing', 3.0),
    ('OTT352', 'Industrial Engineering for Garment Industry', 3.0),
    ('OTT353', 'Basics of Textile Manufacture', 3.0),
    ('OPE351', 'Introduction to Petroleum Refining and Petrochemicals', 3.0),
    ('CPE334', 'Energy Conservation and Management', 3.0),
    ('OPT351', 'Basics of Plastics Processing', 3.0),
    ('OEC351', 'Signals and Systems', 3.0),
    ('OEC352', 'Fundamentals of Electronic Devices and Circuits', 3.0),
    ('CBM348', 'Foundation Skills in Integrated Product Development', 3.0),
    ('CBM333', 'Assistive Technology', 3.0),
    ('OMA352', 'Operations Research', 3.0),
    ('OMA353', 'Algebra and Number Theory', 3.0),
    ('OMA354', 'Linear Algebra', 3.0),
    ('OCE353', 'Lean Concepts, Tools and Practices', 3.0),
    ('OBT352', 'Basics of Microbial Technology', 3.0),
    ('OBT353', 'Basics of Biomolecules', 3.0),
    ('OBT354', 'Fundamentals of Cell and Molecular Biology', 3.0),

    # Open Electives 4
    ('OHS352', 'Project Report Writing', 3.0),
    ('OMA355', 'Advanced Numerical Methods', 3.0),
    ('OMA356', 'Random Processes', 3.0),
    ('OMA357', 'Queuing and Reliability Modelling', 3.0),
    ('OMG354', 'Production and Operations Management for Entrepreneurs', 3.0),
    ('OMG355', 'Multivariate Data Analysis', 3.0),
    ('OME352', 'Additive Manufacturing', 3.0),
    ('CME343', 'New Product Development', 3.0),
    ('OME355', 'Industrial Design & Rapid Prototyping Techniques', 3.0),
    ('MF3010', 'Micro and Precision Engineering', 3.0),
    ('OMF354', 'Cost Management of Engineering Projects', 3.0),
    ('AU3002', 'Batteries and Management system', 3.0),
    ('AU3008', 'Sensors and Actuators', 3.0),
    ('OAS353', 'Space Vehicles', 3.0),
    ('OIM352', 'Management Science', 3.0),
    ('OIM353', 'Production Planning and Control', 3.0),
    ('OIE353', 'Operations Management', 3.0),
    ('OSF352', 'Industrial Hygiene', 3.0),
    ('OSF353', 'Chemical Process Safety', 3.0),
    ('OML352', 'Electrical, Electronic and Magnetic materials', 3.0),
    ('OML353', 'Nanomaterials and Applications', 3.0),
    ('OMR352', 'Hydraulics and Pneumatics', 3.0),
    ('OMR353', 'Sensors', 3.0),
    ('ORA352', 'Concepts in Mobile Robots', 3.0),
    ('MV3501', 'Marine Propulsion', 3.0),
    ('OMV351', 'Marine Merchant Vessels', 3.0),
    ('OMV352', 'Elements of Marine Engineering', 3.0),
    ('CRA332', 'Drone Technologies', 3.0),
    ('OGI352', 'Geographical Information System', 3.0),
    ('OAI352', 'Agriculture Entrepreneurship Development', 3.0),
    ('OEN352', 'Biodiversity Conservation', 3.0),
    ('OEE353', 'Introduction to control systems', 3.0),
    ('OEI354', 'Introduction to Industrial Automation Systems', 3.0),
    ('OCH353', 'Energy Technology', 3.0),
    ('OCH354', 'Surface Science', 3.0),
    ('OFD354', 'Fundamentals of Food Engineering', 3.0),
    ('OFD355', 'Food safety and Quality Regulations', 3.0),
    ('OPY353', 'Nutraceuticals', 3.0),
    ('OTT354', 'Basics of Dyeing and Printing', 3.0),
    ('FT3201', 'Fibre Science', 3.0),
    ('OTT355', 'Garment Manufacturing Technology', 3.0),
    ('OPE363', 'Industrial safety', 3.0),
    ('OPE364', 'Unit Operations in Petro Chemical Industries', 3.0),
    ('OPT352', 'Plastic Materials for Engineers', 3.0),
    ('OPT353', 'Properties and Testing of Plastics', 3.0),
    ('OEC353', 'VLSI Design', 3.0),
    ('CBM370', 'Wearable Devices', 3.0),
    ('CBM356', 'Medical Informatics', 3.0),
    ('OCE354', 'Basics of Integrated Water Resources Management', 3.0),
    ('OBT355', 'Biotechnology for Waste Management', 3.0),
    ('OBT356', 'Lifestyle Diseases', 3.0),
    ('OBT357', 'Biotechnology in Health Care', 3.0)
]

for code, name, credits in electives:
    cursor.execute("""
        INSERT INTO subjects (subject_code, subject_name, credits) 
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE 
            subject_name = VALUES(subject_name), 
            credits = VALUES(credits)
    """, (code, name, credits))

db.commit()
print(f"Successfully inserted/updated {len(electives)} electives.")
cursor.close()
db.close()
