import logging

def main()->None:
    logging.basicConfig(level=logging.DEBUG,
                        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S',
                        filename='logfile.log',  # Specify the log file name
                        )
    logging.debug('this is a debug message') 
    logging.info('this is an info message') 
    logging.warning('this is a warning message')
    logging.error('this is an error message')   
    logging .critical('this is a critical message') 


#this are the logging levels in order. you can set the level to any of these and all after level printed au`tomatically`


if __name__ == "__main__":
    main()