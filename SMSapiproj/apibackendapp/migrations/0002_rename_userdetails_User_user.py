from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("apibackendapp", "0001_initial"),
    ]

    operations = [
        migrations.RenameField(
            model_name="userdetails",
            old_name="User",
            new_name="user",
        ),
    ]
