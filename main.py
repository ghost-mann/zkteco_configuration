from zk import ZK
import csv

passwords_to_try = [0, 12345, 123456, 1234, 99999]

for pwd in passwords_to_try:
    conn = None
    try:
        print(f"Trying password: {pwd}")
        zk_device = ZK('192.168.4.119', port=4370, timeout=30, password=pwd, force_udp=True)
        conn = zk_device.connect()
        print(f"✓ Connected with password: {pwd}")
        
        users = conn.get_users()
        with open('users_backup.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['User ID', 'Name', 'Privilege', 'Card'])
            for user in users:
                writer.writerow([user.user_id, user.name, user.privilege, user.card])
                print(f"ID: {user.user_id} | Name: {user.name}")

        attendance = conn.get_attendance()
        with open('attendance_backup.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['User ID', 'Timestamp', 'Status', 'Punch'])
            for record in attendance:
                writer.writerow([record.user_id, record.timestamp, record.status, record.punch])

        print(f"\nDone! {len(users)} users and {len(attendance)} attendance records saved.")
        conn.disconnect()
        break

    except Exception as e:
        print(f"✗ Failed with password {pwd}: {e}")
        if conn:
            conn.disconnect()