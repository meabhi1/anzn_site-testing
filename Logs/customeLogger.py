import os
import logging

class LogGen:

    @staticmethod
    def Logger():

        folder="Logs"
        os.makedirs(folder,exist_ok=True)

        logging.basicConfig(
            filename=f"{folder}//automation.log",
            format="%(asctime)s-%(levelname)s-%(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True
        )

        logg=logging.getLogger()
        logg.setLevel(logging.INFO)

        return logg
