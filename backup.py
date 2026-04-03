import shutil
import os
from datetime import datetime

def create_backup(source, destination):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"

    output_path = os.path.join(destination, backup_name)

    shutil.make_archive(output_path, 'zip', source)

    return output_path + ".zip"