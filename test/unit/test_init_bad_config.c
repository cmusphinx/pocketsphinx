/* Settings that would lead to a division by zero are refused. */
#include <pocketsphinx.h>

#include "test_macros.h"

static ps_decoder_t *
init_with(char const *name, long value)
{
    ps_config_t *config;
    ps_decoder_t *ps;

    TEST_ASSERT(config =
                ps_config_parse_json(NULL,
                                     "hmm: " MODELDIR "/en-us/en-us "
                                     "lm: " MODELDIR "/en-us/en-us.lm.bin "
                                     "dict: " MODELDIR "/en-us/cmudict-en-us.dict "
                                     "samprate: 16000"));
    TEST_ASSERT(ps_config_set_int(config, name, value));
    ps = ps_init(config);
    ps_config_free(config);
    return ps;
}

int
main(int argc, char *argv[])
{
    ps_decoder_t *ps;

    (void)argc;
    (void)argv;
    TEST_ASSERT(init_with("ds", 0) == NULL);
    TEST_ASSERT(init_with("ds", -1) == NULL);
    /* The ratio is stored in 16 bits, where this is zero. */
    TEST_ASSERT(init_with("ds", 65536) == NULL);
    TEST_ASSERT(init_with("pl_window", -2) == NULL);

    TEST_ASSERT(ps = init_with("ds", 2));
    ps_free(ps);
    TEST_ASSERT(ps = init_with("pl_window", 0));
    ps_free(ps);

    return 0;
}
