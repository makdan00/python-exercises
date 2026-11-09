def lru_cache(max_size):

    def decorator(func):
        cache = {}

        def wrapper(*args, **kwargs):
            wrapper.calls += 1

            key = (args, tuple(sorted(kwargs.items())))

            if key in cache:
                wrapper.hits += 1

                # Remove and reinsert to make this key newest.
                value = cache.pop(key)
                cache[key] = value

                return value

            wrapper.misses += 1

            value = func(*args, **kwargs)

            if max_size != 0:
                cache[key] = value

                if max_size is not None:
                    if len(cache) > max_size:
                        oldest = next(iter(cache))
                        del cache[oldest]

            return value

        wrapper.hits = 0
        wrapper.misses = 0
        wrapper.calls = 0

        def keys():
            return list(cache.keys())

        def clear():
            cache.clear()
            wrapper.hits = 0
            wrapper.misses = 0
            wrapper.calls = 0

        wrapper.keys = keys
        wrapper.clear = clear

        return wrapper

    return decorator


def fifo_cache(max_size):

    def decorator(func):
        cache = {}

        def wrapper(*args, **kwargs):
            wrapper.calls += 1

            key = (args, tuple(sorted(kwargs.items())))

            if key in cache:
                wrapper.hits += 1
                return cache[key]

            wrapper.misses += 1

            value = func(*args, **kwargs)

            if max_size != 0:
                cache[key] = value

                if max_size is not None:
                    if len(cache) > max_size:
                        oldest = next(iter(cache))
                        del cache[oldest]

            return value

        wrapper.hits = 0
        wrapper.misses = 0
        wrapper.calls = 0

        def keys():
            return list(cache.keys())

        def clear():
            cache.clear()
            wrapper.hits = 0
            wrapper.misses = 0
            wrapper.calls = 0

        wrapper.keys = keys
        wrapper.clear = clear

        return wrapper

    return decorator


# Example functions for testing the caches.

@lru_cache(2)
def lru_square(x):
    return x * x


@fifo_cache(2)
def fifo_square(x):
    return x * x

