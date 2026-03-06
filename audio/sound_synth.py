import numpy as np

def white_noise(
        duration: float=1.0,
        amplitude: float=0.5,
        sample_rate: int=44100
        ) -> np.ndarray: 
    """
    Generate White Noise
    """

    # calculate samples needed
    n_samples = int(duration * sample_rate)

    # generate the noise, w/ values between -1 and 1
    noise = np.random.uniform(-1, 1, n_samples)

    # scale by amplitude
    noise *= amplitude
    return noise
