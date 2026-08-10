import os


class TemplateManager:


    def __init__(self):

        self.templates_folder = "templates"



    def get_organizations(self):

        organizations = []


        if not os.path.exists(
            self.templates_folder
        ):
            return organizations


        for name in os.listdir(
            self.templates_folder
        ):

            path = os.path.join(
                self.templates_folder,
                name
            )


            if os.path.isdir(path):

                header = os.path.join(
                    path,
                    "1.jpg"
                )

                signature = os.path.join(
                    path,
                    "2.jpg"
                )


                if (
                    os.path.exists(header)
                    and
                    os.path.exists(signature)
                ):

                    organizations.append(name)


        return organizations



    def get_template_path(
        self,
        organization
    ):

        return os.path.join(
            self.templates_folder,
            organization
        )