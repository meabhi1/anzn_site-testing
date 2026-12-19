import os
import logging

class LogGen:

    @staticmethod
    def Logger():

        folder="Logs"
        os.makedirs(folder, exist_ok=True)

        logging.basicConfig(
            filename= "f{folder}//automation.log",
            format="%(asctime)s-%(levelname)s-%(message)s",
            datefmt="%Y-%m-%d %h-%m-%s",
            force=True

        )

        logger=logging.getLogger()
        logger.setLevel(logging.INFO)

        return logger